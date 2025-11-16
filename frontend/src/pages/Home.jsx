import React, { useState } from 'react';
import LoginButton from '../components/LoginButton';
import EmailList from '../components/EmailList';

const Home = () => {
  const [userId, setUserId] = useState(null);

  // Simulate user login
  const handleLogin = () => {
    // In a real app, this would come from the OAuth flow
    setUserId(1);
  };

  return (
    <div style={{ textAlign: 'center', padding: '20px' }}>
      <h1>Welcome to Email Intelligence Assistant</h1>
      <p>Manage and analyze your emails with AI-powered insights.</p>
      
      {!userId ? (
        <LoginButton onLogin={handleLogin} />
      ) : (
        <div>
          <h2>Your Emails</h2>
          <EmailList userId={userId} />
        </div>
      )}
    </div>
  );
};

export default Home;