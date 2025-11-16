import { render, screen } from '@testing-library/react';
import Home from '../Home';

describe('Home', () => {
  test('renders welcome message', () => {
    render(<Home />);
    const welcomeElement = screen.getByText(/Welcome to Email Intelligence Assistant/i);
    expect(welcomeElement).toBeInTheDocument();
  });

  test('renders login button', () => {
    render(<Home />);
    const loginButton = screen.getByText(/Login with Google/i);
    expect(loginButton).toBeInTheDocument();
  });
});