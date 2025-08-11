# Create professional, minimalistic FrameworkCard CSS for office audience
professional_card_css = '''/* src/components/FrameworkCard.css - Professional Office Theme */
.framework-card {
  width: 100%;
  height: 100vh;
  perspective: 1000px;
  cursor: pointer;
  user-select: none;
  position: relative;
}

.card-inner {
  position: relative;
  width: 100%;
  height: 100%;
  text-align: left;
  transition: transform 0.6s;
  transform-style: preserve-3d;
}

.card-inner.flipped {
  transform: rotateY(180deg);
}

.card-front, .card-back {
  position: absolute;
  width: 100%;
  height: 100%;
  backface-visibility: hidden;
  /* Professional gradient - navy to deep blue */
  background: linear-gradient(135deg, #2c3e50 0%, #3498db 100%);
  border-radius: 16px;
  padding: 32px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.12);
  color: white;
  font-weight: 400;
}

.card-back {
  transform: rotateY(180deg);
  /* Professional gradient - darker tone for back */
  background: linear-gradient(135deg, #34495e 0%, #2c3e50 100%);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.framework-category {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  font-weight: 600;
  opacity: 0.85;
  background: rgba(255, 255, 255, 0.15);
  padding: 8px 16px;
  border-radius: 24px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.card-actions {
  display: flex;
  gap: 12px;
}

.bookmark-btn, .share-btn {
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 12px;
  width: 44px;
  height: 44px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  cursor: pointer;
  transition: all 0.2s ease;
  backdrop-filter: blur(10px);
}

.bookmark-btn:hover, .share-btn:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: rgba(255, 255, 255, 0.3);
  transform: translateY(-1px);
}

.bookmark-btn.bookmarked {
  background: rgba(255, 255, 255, 0.9);
  color: #2c3e50;
  border-color: rgba(255, 255, 255, 0.9);
}

.card-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 28px;
}

.framework-name {
  font-size: 2.25rem;
  font-weight: 700;
  line-height: 1.2;
  margin: 0;
  color: #ffffff;
  font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.framework-definition {
  font-size: 1.125rem;
  line-height: 1.6;
  opacity: 0.92;
  margin: 0;
  font-weight: 400;
  color: #f8f9fa;
}

.framework-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 8px;
}

.tag {
  background: rgba(255, 255, 255, 0.12);
  border: 1px solid rgba(255, 255, 255, 0.15);
  padding: 6px 14px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 500;
  backdrop-filter: blur(10px);
  color: #e9ecef;
}

.example-section, .tip-section {
  margin-bottom: 24px;
}

.example-section h4, .tip-section h4 {
  font-size: 0.95rem;
  font-weight: 700;
  margin: 0 0 12px 0;
  color: #f1f3f4;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, sans-serif;
}

.framework-example, .framework-tip {
  font-size: 1rem;
  line-height: 1.5;
  margin: 0;
  opacity: 0.9;
  color: #f8f9fa;
}

.card-footer {
  display: flex;
  justify-content: center;
  margin-top: 24px;
}

.tap-hint {
  font-size: 0.8rem;
  opacity: 0.6;
  font-weight: 500;
  color: #e9ecef;
  animation: subtle-pulse 3s infinite;
}

@keyframes subtle-pulse {
  0%, 100% { opacity: 0.6; }
  50% { opacity: 0.8; }
}

/* Mobile optimizations */
@media (max-width: 768px) {
  .framework-card {
    padding: 0 12px;
  }
  
  .card-front, .card-back {
    padding: 24px 20px;
    border-radius: 12px;
  }
  
  .framework-name {
    font-size: 1.875rem;
  }
  
  .framework-definition {
    font-size: 1rem;
  }
  
  .framework-category {
    font-size: 11px;
    padding: 6px 12px;
  }
  
  .bookmark-btn, .share-btn {
    width: 40px;
    height: 40px;
  }
}

/* Professional tablet view */
@media (min-width: 769px) and (max-width: 1024px) {
  .card-front, .card-back {
    padding: 40px;
  }
  
  .framework-name {
    font-size: 2.5rem;
  }
}

/* Accessibility improvements */
@media (prefers-reduced-motion: reduce) {
  .card-inner {
    transition: none;
  }
  
  .tap-hint {
    animation: none;
  }
  
  .bookmark-btn:hover, .share-btn:hover {
    transform: none;
  }
}

/* Focus states for keyboard navigation */
.framework-card:focus-visible {
  outline: 2px solid #3498db;
  outline-offset: 4px;
}

.bookmark-btn:focus-visible, .share-btn:focus-visible {
  outline: 2px solid #ffffff;
  outline-offset: 2px;
}

/* High contrast mode */
@media (prefers-contrast: high) {
  .card-front, .card-back {
    border: 2px solid #ffffff;
  }
  
  .framework-category, .tag {
    border: 1px solid #ffffff;
  }
}
'''

with open('FrameworkCard.css', 'w') as f:
    f.write(professional_card_css)

print("✅ Updated FrameworkCard with professional office theme")