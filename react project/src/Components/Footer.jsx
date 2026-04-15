import React from "react";
import { Link } from "react-router-dom";
import "./Footer.css";

function Footer() {
  return (
    <footer className="footer">

      <div className="footer-container">

        <div className="footer-section">
          <h2>ServiceHub</h2>
          <p>
            We provide trusted home and business services 
            with professional experts.
          </p>
        </div>

        <div className="footer-section">
          <h3>Quick Links</h3>
          <ul>
            <li><Link to="/">Home</Link></li>
            <li><Link to="/services">Services</Link></li>
            <li><Link to="/login">Login</Link></li>
            <li><Link to="/register">Register</Link></li>
          </ul>
        </div>

        <div className="footer-section">
          <h3>Services</h3>
          <ul>
            <li>Cleaning</li>
            <li>Painting</li>
            <li>Electrician</li>
            <li>Plumbing</li>
          </ul>
        </div>

        <div className="footer-section">
          <h3>Contact</h3>
          <p>Email: servicehub@gmail.com</p>
          <p>Phone: +91 9876543210</p>
          <p>Location: Kerala, India</p>
        </div>

      </div>

      <div className="footer-bottom">
        © 2026 ServiceHub | All Rights Reserved
      </div>

    </footer>
  );
}

export default Footer;