# Create professional SwipeContainer CSS
professional_swipe_css = '''/* src/components/SwipeContainer.css - Professional Office Theme */
.swipe-container {
  width: 100%;
  height: 100vh;
  position: relative;
  overflow: hidden;
  /* Professional background gradient */
  background: linear-gradient(135deg, #1a252f 0%, #2c3e50 100%);
  touch-action: pan-y;
  user-select: none;
}

.framework-container {
  width: 100%;
  height: 100%;
  position: relative;
  will-change: transform, opacity;
}

.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #1a252f 0%, #2c3e50 100%);
}

.loading-message {
  font-size: 1.25rem;
  color: #e9ecef;
  font-weight: 500;
}

/* Navigation indicators */
.navigation-indicators {
  position: fixed;
  top: 24px;
  left: 24px;
  right: 24px;
  z-index: 100;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.progress-bar {
  flex: 1;
  height: 3px;
  background: rgba(255, 255, 255, 0.2);
  border-radius: 2px;
  margin-right: 20px;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #3498db, #2980b9);
  border-radius: 2px;
  transition: width 0.3s ease;
}

.framework-counter {
  color: white;
  font-size: 0.8rem;
  font-weight: 600;
  background: rgba(255, 255, 255, 0.15);
  padding: 8px 16px;
  border-radius: 20px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, sans-serif;
  letter-spacing: 0.5px;
}

/* Navigation hints */
.navigation-hints {
  position: fixed;
  right: 24px;
  top: 50%;
  transform: translateY(-50%);
  z-index: 100;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.nav-hint {
  background: rgba(255, 255, 255, 0.9);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 12px;
  padding: 10px 16px;
  font-size: 0.8rem;
  font-weight: 600;
  color: #2c3e50;
  cursor: pointer;
  transition: all 0.2s ease;
  backdrop-filter: blur(10px);
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1);
  font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, sans-serif;
}

.nav-hint:hover {
  background: rgba(255, 255, 255, 0.95);
  transform: translateX(-2px);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.15);
}

.nav-hint:active {
  transform: translateX(0);
}

/* Category indicator */
.category-indicator {
  position: fixed;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 100;
  background: rgba(255, 255, 255, 0.9);
  color: #2c3e50;
  padding: 10px 24px;
  border-radius: 24px;
  font-size: 0.8rem;
  font-weight: 700;
  backdrop-filter: blur(10px);
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

/* Mobile responsiveness */
@media (max-width: 768px) {
  .navigation-indicators {
    top: 16px;
    left: 16px;
    right: 16px;
  }
  
  .navigation-hints {
    right: 16px;
    gap: 12px;
  }
  
  .nav-hint {
    padding: 8px 12px;
    font-size: 0.75rem;
    border-radius: 10px;
  }
  
  .category-indicator {
    bottom: 16px;
    padding: 8px 20px;
    font-size: 0.75rem;
  }
  
  .framework-counter {
    padding: 6px 12px;
    font-size: 0.75rem;
  }
}

/* Tablet landscape - professional view */
@media (min-width: 769px) and (max-width: 1024px) and (orientation: landscape) {
  .navigation-indicators {
    top: 20px;
    left: 20px;
    right: 20px;
  }
  
  .navigation-hints {
    right: 20px;
  }
  
  .category-indicator {
    bottom: 20px;
  }
}

/* Desktop optimization */
@media (min-width: 1025px) {
  .navigation-hints {
    right: 32px;
  }
  
  .navigation-indicators {
    top: 32px;
    left: 32px;
    right: 32px;
  }
  
  .category-indicator {
    bottom: 32px;
  }
}

/* High contrast mode support */
@media (prefers-contrast: high) {
  .progress-bar, .framework-counter, .nav-hint, .category-indicator {
    border: 2px solid #ffffff;
  }
}

/* Accessibility improvements */
@media (prefers-reduced-motion: reduce) {
  .progress-fill {
    transition: none;
  }
  
  .nav-hint {
    transition: none;
  }
  
  .nav-hint:hover {
    transform: none;
  }
}

/* Focus states for keyboard navigation */
.nav-hint:focus-visible {
  outline: 2px solid #3498db;
  outline-offset: 2px;
}

/* Dark mode optimization (already dark, but for consistency) */
@media (prefers-color-scheme: dark) {
  .loading {
    background: linear-gradient(135deg, #1a252f 0%, #2c3e50 100%);
  }
  
  .loading-message {
    color: #f8f9fa;
  }
}

/* Professional hover states */
@media (hover: hover) and (pointer: fine) {
  .swipe-container {
    cursor: grab;
  }
  
  .swipe-container:active {
    cursor: grabbing;
  }
}
'''

with open('SwipeContainer.css', 'w') as f:
    f.write(professional_swipe_css)

print("✅ Updated SwipeContainer with professional office theme")