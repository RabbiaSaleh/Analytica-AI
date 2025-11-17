#!/usr/bin/env python3
import sys
from PyQt5.QtWidgets import QApplication
from gui.interface import MainInterface
from gui.theme import ThemeManager
from utils.logger import Logger

def main():
    """Main entry point for AgentPro"""
    logger = Logger()
    logger.info("Starting AgentPro application...")
    
    app = QApplication(sys.argv)
    app.setApplicationName("AgentPro")
    
    ThemeManager.apply_theme(app, "light")
    
    window = MainInterface()
    window.show()
    
    logger.info("AgentPro window displayed")
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
