import { render, screen, fireEvent } from '@testing-library/react';
import LoginButton from '../LoginButton';

// Mock the window.location object
delete window.location;
window.location = { href: '' };

describe('LoginButton', () => {
  test('renders login button', () => {
    render(<LoginButton />);
    const buttonElement = screen.getByText(/Login with Google/i);
    expect(buttonElement).toBeInTheDocument();
  });

  test('redirects to OAuth endpoint when clicked', () => {
    render(<LoginButton />);
    const buttonElement = screen.getByText(/Login with Google/i);
    fireEvent.click(buttonElement);
    expect(window.location.href).toBe('/api/v1/auth/google/login');
  });
});