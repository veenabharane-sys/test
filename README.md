# 🚀 Prototype App

A modern, interactive web application prototype built with React and Vite. This prototype showcases various UI components and interactive features with a beautiful, responsive design.

## ✨ Features

- **🎨 Modern UI Design** - Clean, responsive interface with smooth animations
- **🌓 Dark/Light Theme Toggle** - Switch between themes with a single click
- **🔢 Interactive Counter** - Increment, decrement, and reset functionality
- **📝 Todo Management** - Add, complete, and delete todos with persistence
- **📱 Responsive Design** - Optimized for all device sizes
- **⚡ Fast Development** - Built with Vite for rapid development experience

## 🛠️ Tech Stack

- **Frontend Framework**: React 18
- **Build Tool**: Vite
- **Styling**: CSS3 with CSS Variables
- **State Management**: React Hooks (useState, useEffect)
- **Package Manager**: npm

## 🚀 Getting Started

### Prerequisites

- Node.js (version 16 or higher)
- npm (comes with Node.js)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd prototype-app
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

4. Open your browser and navigate to `http://localhost:3000`

### Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build

## 🎯 Usage

### Counter Section
- Use the `+` and `-` buttons to increment/decrement the counter
- Click the "Reset" button to return to zero

### Todo List
- Type a todo item in the input field
- Press Enter or click "Add" to add it to the list
- Check the checkbox to mark as complete
- Click the `×` button to delete a todo

### Theme Toggle
- Click the moon/sun icon in the top-right corner to switch themes
- The entire app will smoothly transition between light and dark modes

## 🎨 Design Features

- **CSS Variables** for consistent theming
- **Smooth Transitions** and hover effects
- **Box Shadows** for depth and modern feel
- **Responsive Grid** layout that adapts to screen size
- **Accessibility** considerations with proper contrast and focus states

## 📱 Responsive Breakpoints

- **Mobile**: < 768px - Single column layout, adjusted spacing
- **Tablet**: 768px - 1024px - Optimized for medium screens
- **Desktop**: > 1024px - Full feature layout with grid systems

## 🔧 Customization

The app uses CSS variables for easy customization. You can modify colors, spacing, and other design tokens in the `:root` section of `src/App.css`:

```css
:root {
  --primary-color: #6366f1;
  --secondary-color: #8b5cf6;
  --radius: 8px;
  /* ... more variables */
}
```

## 📁 Project Structure

```
prototype-app/
├── src/
│   ├── App.jsx          # Main application component
│   ├── App.css          # Application styles
│   ├── main.jsx         # React entry point
│   └── index.css        # Base styles
├── index.html           # HTML template
├── package.json         # Dependencies and scripts
├── vite.config.js       # Vite configuration
└── README.md            # This file
```

## 🚀 Deployment

To build for production:

```bash
npm run build
```

The built files will be in the `dist/` directory, ready for deployment to any static hosting service.

## 🤝 Contributing

This is a prototype project, but contributions are welcome! Feel free to:

- Add new features
- Improve the UI/UX
- Fix bugs
- Enhance performance
- Add tests

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Built with [React](https://reactjs.org/)
- Powered by [Vite](https://vitejs.dev/)
- Icons from [Emoji](https://emojipedia.org/)

---

**Happy prototyping! 🎉**