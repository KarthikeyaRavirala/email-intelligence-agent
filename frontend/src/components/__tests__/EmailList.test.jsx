import { render, screen } from '@testing-library/react';
import EmailList from '../EmailList';

// Mock the emailService
vi.mock('../../api/emailService', () => ({
  emailService: {
    getUserEmails: vi.fn()
  }
}));

describe('EmailList', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  test('renders loading state', () => {
    require('../../api/emailService').emailService.getUserEmails.mockImplementation(() => new Promise(() => {}));
    
    render(<EmailList userId={1} />);
    const loadingElement = screen.getByText(/Loading emails/i);
    expect(loadingElement).toBeInTheDocument();
  });

  test('renders empty state', async () => {
    require('../../api/emailService').emailService.getUserEmails.mockResolvedValue([]);
    
    render(<EmailList userId={1} />);
    
    // Wait for the component to update
    const emptyElement = await screen.findByText(/No emails found/i);
    expect(emptyElement).toBeInTheDocument();
  });
});