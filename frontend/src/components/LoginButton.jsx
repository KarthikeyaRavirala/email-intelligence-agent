const LoginButton = ({ onLogin }) => {
  const handleLogin = () => {
    // In a real implementation, this would redirect to the backend OAuth endpoint
    // window.location.href = '/api/v1/auth/google/login';
    // For demo purposes, we'll just call the onLogin callback
    if (onLogin) {
      onLogin();
    }
  };

  return (
    <button onClick={handleLogin}>
      Login with Google
    </button>
  );
};

export default LoginButton;