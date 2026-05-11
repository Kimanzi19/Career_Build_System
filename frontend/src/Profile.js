import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { 
  User, 
  History, 
  Bookmark, 
  Search,
  Trash2,
  ExternalLink,
  ArrowLeft,
  Calendar
} from 'lucide-react';
import axios from 'axios';

function Profile({ user, onBack, refreshTrigger }) {
  const [activeTab, setActiveTab] = useState('overview');
  const [profile, setProfile] = useState(null);
  const [history, setHistory] = useState([]);
  const [savedCareers, setSavedCareers] = useState([]);
  const [loading, setLoading] = useState(true);

  const fetchProfileData = async () => {
    try {
      const [profileRes, historyRes, savedRes] = await Promise.all([
        axios.get(`https://salvage-single-payday.ngrok-free.dev /api/user/profile?user_id=${user.id}`),
        axios.get(`https://salvage-single-payday.ngrok-free.dev /api/user/history?user_id=${user.id}`),
        axios.get(`https://salvage-single-payday.ngrok-free.dev /api/user/saved?user_id=${user.id}`)
      ]);
      
      setProfile(profileRes.data);
      setHistory(historyRes.data.history);
      setSavedCareers(savedRes.data.saved_careers);
    } catch (err) {
      console.error("Error fetching profile:", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchProfileData();
  }, [user.id]);

  useEffect(() => {
    if (refreshTrigger > 0) {
      fetchProfileData();
    }
  }, [refreshTrigger]);

  const removeSavedCareer = async (title) => {
    try {
      await axios.delete(`https://salvage-single-payday.ngrok-free.dev /api/user/saved?user_id=${user.id}&career_title=${encodeURIComponent(title)}`);
      setSavedCareers(savedCareers.filter(c => c.title !== title));
    } catch (err) {
      console.error("Error removing saved career:", err);
    }
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  if (loading) {
    return (
      <div className="profile-container">
        <div className="loading-spinner" />
      </div>
    );
  }

  return (
    <div className="profile-container">
      <motion.div 
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="profile-header"
      >
        <button onClick={onBack} className="back-btn">
          <ArrowLeft size={20} />
          <span>Back to Dashboard</span>
        </button>
        
        <div className="profile-title">
          <div className="profile-avatar">
            <User size={32} />
          </div>
          <div>
            <h2>{profile?.user.name}</h2>
            <p>{profile?.user.email}</p>
          </div>
        </div>
      </motion.div>

      <div className="profile-tabs">
        <button 
          className={`tab ${activeTab === 'overview' ? 'active' : ''}`}
          onClick={() => setActiveTab('overview')}
        >
          <User size={18} />
          Overview
        </button>
        <button 
          className={`tab ${activeTab === 'saved' ? 'active' : ''}`}
          onClick={() => setActiveTab('saved')}
        >
          <Bookmark size={18} />
          Saved Careers
          {savedCareers.length > 0 && <span className="badge">{savedCareers.length}</span>}
        </button>
        <button 
          className={`tab ${activeTab === 'history' ? 'active' : ''}`}
          onClick={() => setActiveTab('history')}
        >
          <History size={18} />
          Search History
        </button>
      </div>

      <div className="profile-content">
        {activeTab === 'overview' && (
          <motion.div 
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="overview-section"
          >
            <div className="stats-grid">
              <div className="stat-card">
                <Search size={24} />
                <div>
                  <h3>{profile?.stats.total_searches}</h3>
                  <p>Total Searches</p>
                </div>
              </div>
              <div className="stat-card">
                <Bookmark size={24} />
                <div>
                  <h3>{savedCareers.length}</h3>
                  <p>Saved Careers</p>
                </div>
              </div>
              <div className="stat-card">
                <User size={24} />
                <div>
                  <h3>{profile?.user.education_level || 'Not set'}</h3>
                  <p>Education Level</p>
                </div>
              </div>
            </div>

            {savedCareers.length > 0 && (
              <div className="recent-saved">
                <h3>Recently Saved</h3>
                <div className="saved-preview">
                  {savedCareers.slice(0, 3).map((career, idx) => (
                    <div key={idx} className="saved-mini-card">
                      <h4>{career.title}</h4>
                      <span>{Math.round(career.match_score * 100)}% match</span>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </motion.div>
        )}

        {activeTab === 'saved' && (
          <motion.div 
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="saved-section"
          >
            {savedCareers.length === 0 ? (
              <div className="empty-state">
                <Bookmark size={48} />
                <p>No saved careers yet</p>
                <button onClick={onBack} className="primary-btn">
                  Find Careers
                </button>
              </div>
            ) : (
              <div className="saved-list">
                {savedCareers.map((career, idx) => (
                  <motion.div 
                    key={idx}
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: idx * 0.05 }}
                    className="saved-card"
                  >
                    <div className="saved-header">
                      <h3>{career.title}</h3>
                      <span className="match-badge">
                        {Math.round(career.match_score * 100)}% match
                      </span>
                    </div>
                    <p className="saved-desc">{career.description}</p>
                    {career.notes && (
                      <p className="saved-notes">{career.notes}</p>
                    )}
                    <div className="saved-footer">
                      <span className="saved-date">
                        <Calendar size={14} />
                        Saved {formatDate(career.saved_at)}
                      </span>
                      <div className="saved-actions">
                        {career.url && (
                          <a 
                            href={career.url} 
                            target="_blank" 
                            rel="noopener noreferrer"
                            className="action-btn"
                          >
                            <ExternalLink size={16} />
                          </a>
                        )}
                        <button 
                          onClick={() => removeSavedCareer(career.title)}
                          className="action-btn delete"
                        >
                          <Trash2 size={16} />
                        </button>
                      </div>
                    </div>
                  </motion.div>
                ))}
              </div>
            )}
          </motion.div>
        )}

        {activeTab === 'history' && (
          <motion.div 
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="history-section"
          >
            {history.length === 0 ? (
              <div className="empty-state">
                <History size={48} />
                <p>No search history yet</p>
              </div>
            ) : (
              <div className="history-list">
                {history.map((item, idx) => (
                  <motion.div 
                    key={item.id}
                    initial={{ opacity: 0, x: -10 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: idx * 0.05 }}
                    className="history-item"
                  >
                    <div className="history-query">
                      <Search size={16} />
                      <p>"{item.query}"</p>
                    </div>
                    <div className="history-careers">
                      {item.careers.map((career, cidx) => (
                        <span key={cidx} className="history-career-tag">
                          {career.title} ({career.score}%)
                        </span>
                      ))}
                    </div>
                    <span className="history-time">{formatDate(item.timestamp)}</span>
                  </motion.div>
                ))}
              </div>
            )}
          </motion.div>
        )}
      </div>
    </div>
  );
}

export default Profile;