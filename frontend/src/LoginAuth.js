import React, { useState } from 'react';
import axios from 'axios';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Mail, 
  Lock, 
  User, 
  GraduationCap, 
  ArrowRight,
  CheckCircle,
  AlertCircle,
  Eye,
  EyeOff,
  Sparkles
} from 'lucide-react';

function LoginAuth({ onLoginSuccess }) {
  const [isRegistering, setIsRegistering] = useState(false);
  const [formData, setFormData] = useState({ 
    name: '', 
    email: '', 
    password: '', 
    education: '' 
  });
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [showPassword, setShowPassword] = useState(false);
  const [focusedField, setFocusedField] = useState(null);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
    if (error) setError('');
  };

  const validateForm = () => {
    if (isRegistering && !formData.name.trim()) {
      setError('Please enter your full name');
      return false;
    }
    if (!formData.email.trim() || !formData.email.includes('@')) {
      setError('Please enter a valid email address');
      return false;
    }
    if (formData.password.length < 6) {
      setError('Password must be at least 6 characters');
      return false;
    }
    if (isRegistering && !formData.education) {
      setError('Please select your education level');
      return false;
    }
    return true;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!validateForm()) return;

    setIsLoading(true);
    setError('');
    
    const endpoint = isRegistering ? '/api/register' : '/api/login';
    const url = `https://salvage-single-payday.ngrok-free.dev ${endpoint}`;

    try {
      const response = await axios.post(url, formData);
      
      if (isRegistering) {
        // Success animation then switch to login
        setTimeout(() => {
          setIsRegistering(false);
          setFormData({ name: '', email: '', password: '', education: '' });
          setError('');
        }, 1500);
      } else {
        onLoginSuccess(response.data.user);
      }
    } catch (err) {
      setError(err.response?.data?.error || "Connection failed. Please try again.");
    } finally {
      setIsLoading(false);
    }
  };

  const toggleMode = () => {
    setIsRegistering(!isRegistering);
    setError('');
    setFormData({ name: '', email: '', password: '', education: '' });
  };

  const inputVariants = {
    focused: { scale: 1.02, transition: { type: "spring", stiffness: 300 } },
    unfocused: { scale: 1 }
  };

  return (
    <motion.div 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="auth-container"
    >
      {/* Logo Section */}
      <div className="auth-header">
        <div className="auth-logo">
          <Sparkles size={32} />
        </div>
        <h2>{isRegistering ? 'Create Account' : 'Welcome Back'}</h2>
        <p>{isRegistering ? 'Start your career journey today' : 'Sign in to continue your exploration'}</p>
      </div>

      {/* Tab Switcher */}
      <div className="auth-tabs">
        <button 
          className={`auth-tab ${!isRegistering ? 'active' : ''}`}
          onClick={() => !isRegistering || toggleMode()}
        >
          Sign In
        </button>
        <button 
          className={`auth-tab ${isRegistering ? 'active' : ''}`}
          onClick={() => isRegistering || toggleMode()}
        >
          Sign Up
        </button>
      </div>

      <form onSubmit={handleSubmit}>
        <AnimatePresence mode="wait">
          {isRegistering && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: 'auto' }}
              exit={{ opacity: 0, height: 0 }}
              className="register-fields"
            >
              <div className={`form-group ${focusedField === 'name' ? 'focused' : ''}`}>
                <label>
                  <User size={16} />
                  Full Name
                </label>
                <motion.div variants={inputVariants} animate={focusedField === 'name' ? 'focused' : 'unfocused'}>
                  <input
                    name="name"
                    type="text"
                    placeholder="John Doe"
                    value={formData.name}
                    onChange={handleChange}
                    onFocus={() => setFocusedField('name')}
                    onBlur={() => setFocusedField(null)}
                  />
                </motion.div>
              </div>

              <div className={`form-group ${focusedField === 'education' ? 'focused' : ''}`}>
                <label>
                  <GraduationCap size={16} />
                  Education Level
                </label>
                <motion.div variants={inputVariants} animate={focusedField === 'education' ? 'focused' : 'unfocused'}>
                  <select
                    name="education"
                    value={formData.education}
                    onChange={handleChange}
                    onFocus={() => setFocusedField('education')}
                    onBlur={() => setFocusedField(null)}
                  >
                    <option value="">Select your level</option>
                    <option value="High School">High School</option>
                    <option value="Undergraduate">Undergraduate</option>
                    <option value="Graduate">Graduate</option>
                    <option value="Postgraduate">Postgraduate</option>
                  </select>
                </motion.div>
              </div>
            </motion.div>
          )}
        </AnimatePresence>

        <div className={`form-group ${focusedField === 'email' ? 'focused' : ''}`}>
          <label>
            <Mail size={16} />
            Email Address
          </label>
          <motion.div variants={inputVariants} animate={focusedField === 'email' ? 'focused' : 'unfocused'}>
            <input
              name="email"
              type="email"
              placeholder="you@example.com"
              value={formData.email}
              onChange={handleChange}
              onFocus={() => setFocusedField('email')}
              onBlur={() => setFocusedField(null)}
            />
          </motion.div>
        </div>

        <div className={`form-group ${focusedField === 'password' ? 'focused' : ''}`}>
          <label>
            <Lock size={16} />
            Password
          </label>
          <motion.div variants={inputVariants} animate={focusedField === 'password' ? 'focused' : 'unfocused'} className="password-input-wrapper">
            <input
              name="password"
              type={showPassword ? 'text' : 'password'}
              placeholder={isRegistering ? 'Create a strong password' : 'Enter your password'}
              value={formData.password}
              onChange={handleChange}
              onFocus={() => setFocusedField('password')}
              onBlur={() => setFocusedField(null)}
            />
            <button
              type="button"
              className="password-toggle"
              onClick={() => setShowPassword(!showPassword)}
            >
              {showPassword ? <EyeOff size={18} /> : <Eye size={18} />}
            </button>
          </motion.div>
          {isRegistering && formData.password && (
            <div className="password-strength">
              <div className="strength-bar">
                <motion.div 
                  className="strength-fill"
                  initial={{ width: 0 }}
                  animate={{ 
                    width: `${Math.min((formData.password.length / 12) * 100, 100)}%`,
                    backgroundColor: formData.password.length > 8 ? '#10b981' : formData.password.length > 5 ? '#f59e0b' : '#ef4444'
                  }}
                />
              </div>
              <span className="strength-text">
                {formData.password.length > 8 ? 'Strong password' : formData.password.length > 5 ? 'Good password' : 'Too weak'}
              </span>
            </div>
          )}
        </div>

        {error && (
          <motion.div 
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            className="error-message"
          >
            <AlertCircle size={18} />
            <span>{error}</span>
          </motion.div>
        )}

        <motion.button
          type="submit"
          className="submit-btn"
          disabled={isLoading}
          whileHover={{ scale: 1.02 }}
          whileTap={{ scale: 0.98 }}
        >
          {isLoading ? (
            <div className="loading-spinner" />
          ) : (
            <>
              <span>{isRegistering ? 'Create Account' : 'Sign In'}</span>
              <ArrowRight size={18} />
            </>
          )}
        </motion.button>
      </form>

      <div className="auth-footer">
        <p>
          {isRegistering ? 'Already have an account?' : "Don't have an account?"}
          <button 
            className="toggle-btn"
            onClick={toggleMode}
            type="button"
          >
            {isRegistering ? 'Sign In' : 'Create one'}
          </button>
        </p>
      </div>
    </motion.div>
  );
}

export default LoginAuth;