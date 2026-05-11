import React, { useState, useEffect, useCallback, memo } from 'react';
import axios from 'axios';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Sparkles, 
  LogOut, 
  User, 
  Loader2, 
  Brain,
  Target,
  ArrowRight,
  BookOpen,
  Bookmark
} from 'lucide-react';
import LoginAuth from './LoginAuth';
import Chatbot from './Chatbot';
import Profile from './Profile';
import './App.css';

const CareerCard = memo(({ career, index, userId, onSave }) => {
  const [isSaved, setIsSaved] = useState(false);
  
  const handleSave = async () => {
    try {
      await axios.post('https://salvage-single-payday.ngrok-free.dev /api/user/saved', {
        user_id: userId,
        title: career.title,
        description: career.description,
        url: career.url,
        match_score: career.score
      });
      setIsSaved(true);
      if (onSave) onSave();
    } catch (err) {
      if (err.response?.status === 409) {
        setIsSaved(true);
        if (onSave) onSave();
      }
    }
  };

  const scorePercent = Math.round(career.score * 100);
  const scoreColor = career.score > 0.8 ? '#10b981' : career.score > 0.6 ? '#8b5cf6' : '#f59e0b';
  
  return (
    <motion.div 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.1 }}
      className="career-card"
    >
      <div className="card-glow" />
      
      <div className="card-header">
        <div className="rank-badge">#{index + 1}</div>
        <h4>{career.title}</h4>
      </div>

      <div className="match-indicator">
        <svg className="progress-ring" viewBox="0 0 100 100">
          <circle className="progress-ring-bg" cx="50" cy="50" r="45" />
          <circle 
            className="progress-ring-fill"
            cx="50" cy="50" r="45"
            strokeDasharray={`${career.score * 283} 283`}
            style={{ stroke: scoreColor }}
          />
        </svg>
        <div className="score-text">
          <span className="score-value">{scorePercent}%</span>
          <span className="score-label">Match</span>
        </div>
      </div>

      <p className="career-description">{career.description}</p>

      <div className="card-actions">
        {career.url && (
          <a 
            href={career.url}
            target="_blank"
            rel="noopener noreferrer"
            className="learning-btn"
          >
            <BookOpen size={18} />
            <span>Start Learning</span>
            <ArrowRight size={16} />
          </a>
        )}
        
        <button 
          onClick={handleSave}
          className={`save-btn ${isSaved ? 'saved' : ''}`}
          disabled={isSaved}
        >
          <Bookmark size={18} fill={isSaved ? "currentColor" : "none"} />
          {isSaved ? 'Saved' : 'Save'}
        </button>
      </div>
    </motion.div>
  );
});

function App() {
  const [user, setUser] = useState(null);
  const [skills, setSkills] = useState('');
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(false);
  const [isFocused, setIsFocused] = useState(false);
  const [showProfile, setShowProfile] = useState(false);
  const [savedCareersCount, setSavedCareersCount] = useState(0);

  useEffect(() => {
    const savedUser = localStorage.getItem('gvcb_user');
    if (savedUser) {
      setUser(JSON.parse(savedUser));
    }
  }, []);

  const handleLoginSuccess = useCallback((userData) => {
    setUser(userData);
    localStorage.setItem('gvcb_user', JSON.stringify(userData));
  }, []);

  const handleLogout = useCallback(() => {
    setUser(null);
    localStorage.removeItem('gvcb_user');
    setRecommendations([]);
    setSkills('');
  }, []);

  const handleRecommend = useCallback(async () => {
    if (!skills.trim()) return;
    
    setLoading(true);
    setRecommendations([]);
    
    try {
      const response = await axios.post('https://salvage-single-payday.ngrok-free.dev /api/recommend', { 
        skills,
        user_id: user?.id 
      });
      setRecommendations(response.data);
    } catch (err) {
      alert("Error getting recommendations");
    }
    setLoading(false);
  }, [skills, user]);

  const handleCareerSaved = useCallback(() => {
    setSavedCareersCount(prev => prev + 1);
  }, []);

  const handleProfileOpen = useCallback(async () => {
    setShowProfile(true);
  }, []);

  if (!user) {
    return (
      <div className="app-landing">
        <div className="gradient-bg" />
        <div className="landing-header">
          <div className="logo-container">
            <Brain className="logo-icon" />
            <h1>Great Venture Career Build System</h1>
          </div>
          <p className="tagline">AI-Powered Career Discovery</p>
        </div>
        <LoginAuth onLoginSuccess={handleLoginSuccess} />
      </div>
    );
  }

  if (showProfile) {
    return (
      <Profile 
        user={user} 
        onBack={() => setShowProfile(false)} 
        refreshTrigger={savedCareersCount}
      />
    );
  }

  return (
    <div className="app-dashboard">
      <div className="mesh-gradient" />
      
      <nav className="glass-nav">
        <div className="nav-brand">
          <Brain className="nav-logo" />
          <span className="brand-text">GVCBS</span>
        </div>
        
        <div className="nav-user">
          <div className="user-badge" onClick={handleProfileOpen} style={{cursor: 'pointer'}}>
            <User size={18} />
            <span>{user.name}</span>
          </div>
          <button onClick={handleLogout} className="logout-btn">
            <LogOut size={18} />
            <span>Logout</span>
          </button>
        </div>
      </nav>

      <main className="dashboard-main">
        <section className="hero-section">
          <div className="hero-content">
            <div className="hero-badge">
              <Sparkles size={16} />
              <span>AI-Powered Matching</span>
            </div>
            
            <h2 className="hero-title">
              Discover Your Perfect <span className="gradient-text">Career Path</span>
            </h2>
            
            <p className="hero-subtitle">
              Describe your skills, passions, and interests. Our AI will analyze and match you with ideal career opportunities.
            </p>

            <div className={`input-wrapper ${isFocused ? 'focused' : ''}`}>
              <div className="input-icon">
                <Target size={20} />
              </div>
              <textarea
                value={skills}
                onChange={(e) => setSkills(e.target.value)}
                onFocus={() => setIsFocused(true)}
                onBlur={() => setIsFocused(false)}
                placeholder="e.g., I love solving problems with code, analyzing data, and creating visual designs..."
                rows="3"
              />
              <div className="input-glow" />
            </div>

            <button 
              onClick={handleRecommend} 
              disabled={loading || !skills.trim()}
              className="primary-btn"
            >
              {loading ? (
                <>
                  <Loader2 className="spin" size={20} />
                  <span>Analyzing...</span>
                </>
              ) : (
                <>
                  <Sparkles size={20} />
                  <span>Get Recommendations</span>
                  <ArrowRight size={18} />
                </>
              )}
            </button>
          </div>
        </section>

        {loading && (
          <section className="loading-section">
            <div className="skeleton-grid">
              {[1, 2, 3].map((i) => (
                <div key={i} className="skeleton-card">
                  <div className="skeleton-header" />
                  <div className="skeleton-score" />
                  <div className="skeleton-text" />
                </div>
              ))}
            </div>
          </section>
        )}

        {recommendations.length > 0 && !loading && (
          <section className="results-section">
            <div className="results-header">
              <h3>Your Top Matches</h3>
              <p>Based on your unique skill profile</p>
            </div>

            <div className="cards-grid">
              {recommendations.map((career, index) => (
                <CareerCard 
                  key={index} 
                  career={career} 
                  index={index} 
                  userId={user.id}
                  onSave={handleCareerSaved}
                />
              ))}
            </div>
          </section>
        )}
      </main>

      <Chatbot />
    </div>
  );
}

export default App;