# NexusAI Dashboard UI

A modern, futuristic dashboard interface for AI, Data Science, Machine Learning, and Cloud Computing platforms.

## Features

- **Landing Page**: Hero section with illustrations and CTAs
- **Authentication**: Login and Signup pages with form validation
- **Dashboard**: Full-featured analytics dashboard with:
  - Sidebar navigation
  - Top search bar
  - AI analytics cards and graphs
  - User profile section
  - Data visualization widgets
  - Notifications & settings

## Design Elements

- **Theme**: Dark theme with black/blue/purple cyber look
- **Accents**: Neon Cyan, Electric Blue, and Purple gradients
- **Effects**: Glassmorphism and neumorphism lighting
- **Typography**: Futuristic Orbitron headings with Exo 2 body text
- **Animations**: Floating elements, particles, and interactive components

## Pages Included

1. `index.html` - Landing page with hero section
2. `login.html` - User login page
3. `signup.html` - User registration page
4. `dashboard.html` - Main dashboard after login

## How to Run

1. Clone or download this repository
2. Open any HTML file directly in your browser, or
3. Use a local server for best results:
   ```bash
   # Using Python
   python -m http.server 8000
   
   # Using Node.js (if you have http-server installed)
   npx http-server
   
   # Using VS Code Live Server extension
   # Right-click on index.html and select "Open with Live Server"
   ```
4. Navigate to `http://localhost:8000` in your browser

## Technologies Used

- HTML5
- CSS3 (Flexbox, Grid, Custom Properties)
- JavaScript (ES6+)
- Google Fonts (Orbitron, Exo 2)
- Font Awesome Icons
- Pure CSS animations and transitions

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Customization

To customize colors, fonts, or other design elements:
1. Edit `css/styles.css`
2. Modify the CSS variables in the `:root` selector
3. Adjust breakpoints in the responsive design section

## Notes

- All functionality is client-side simulated
- Form submissions are for demonstration purposes only
- Real implementation would require backend integration