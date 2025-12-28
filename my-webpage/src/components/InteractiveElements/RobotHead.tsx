import React, { useState, useEffect, useRef } from 'react';
import styles from './RobotHead.module.css';

const RobotHead: React.FC = () => {
  const [position, setPosition] = useState({ x: 0, y: 0 });
  const [isVisible, setIsVisible] = useState(true);
  const robotHeadRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const handleMouseMove = (e: MouseEvent) => {
      if (robotHeadRef.current) {
        // Calculate position to center the robot head on the cursor
        const rect = robotHeadRef.current.getBoundingClientRect();
        const centerX = e.clientX - rect.width / 2;
        const centerY = e.clientY - rect.height / 2;

        setPosition({ x: centerX, y: centerY });
        setIsVisible(true);
      }
    };

    const handleMouseLeave = () => {
      setIsVisible(false);
    };

    // Add event listeners
    window.addEventListener('mousemove', handleMouseMove);
    window.addEventListener('mouseleave', handleMouseLeave);

    // Cleanup event listeners on component unmount
    return () => {
      window.removeEventListener('mousemove', handleMouseMove);
      window.removeEventListener('mouseleave', handleMouseLeave);
    };
  }, []);

  return (
    <div
      ref={robotHeadRef}
      className={`${styles.robotHead} ${isVisible ? styles.visible : styles.hidden}`}
      style={{
        left: `${position.x}px`,
        top: `${position.y}px`,
        transition: 'opacity 0.2s ease',
      }}
    >
      <div className={styles.robotFace}>
        <div className={styles.robotEye}></div>
        <div className={styles.robotEye}></div>
        <div className={styles.robotMouth}></div>
      </div>
    </div>
  );
};

export default RobotHead;