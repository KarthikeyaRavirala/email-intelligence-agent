import React, { useState, useEffect } from 'react';
import { emailService } from '../api/emailService';

const EmailList = ({ userId }) => {
  const [emails, setEmails] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchEmails = async () => {
      if (!userId) return;
      
      try {
        setLoading(true);
        const data = await emailService.getUserEmails(userId);
        setEmails(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchEmails();
  }, [userId]);

  if (loading) return <div>Loading emails...</div>;
  if (error) return <div>Error: {error}</div>;

  return (
    <div>
      <h2>Emails</h2>
      {emails.length === 0 ? (
        <p>No emails found.</p>
      ) : (
        <ul>
          {emails.map((email) => (
            <li key={email.id}>
              <strong>{email.subject}</strong> - From: {email.from_email}
              <p>{email.body.substring(0, 100)}...</p>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default EmailList;