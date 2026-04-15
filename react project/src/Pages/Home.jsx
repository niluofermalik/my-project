import React, { useState } from "react";
import "./Home.css";

const Home = () => {

const [activeIndex, setActiveIndex] = useState(null);

const toggleAccordion = (index) => {
setActiveIndex(activeIndex === index ? null : index);
};

const services = [
{ name: "Painting", image: "https://images.unsplash.com/photo-1574359411659-15573a27fd0c?w=600" },
{ name: "Cleaning", image: "https://plus.unsplash.com/premium_photo-1663011218145-c1d0c3ba3542?w=600" },
{ name: "Gardening", image: "https://plus.unsplash.com/premium_photo-1680286739871-01142bc609df?w=600" },
{ name: "Electrician", image: "https://plus.unsplash.com/premium_photo-1682086494838-6410429123a6?w=600" },
{ name: "Plumbing", image: "https://plus.unsplash.com/premium_photo-1664301972519-506636f0245d?w=600" },
{ name: "Cooking", image: "https://images.unsplash.com/photo-1653233797467-1a528819fd4f?w=600" }
];

const whyItems = [
{ title: "Experienced Team", content: "Our team has years of experience delivering quality services." },
{ title: "Quality Work", content: "We focus on top-notch quality in every project." },
{ title: "Customer Satisfaction", content: "Your satisfaction is our top priority." },
];

return (

<div className="home-page">

{/* Hero About */}

<section className="about-section">

<h1>Welcome to ServiceHub</h1>

<p>
We provide premium home and business services
with trusted professionals.
</p>

<div className="about-buttons">
<button onClick={()=>window.location.href="/login"}>
Login
</button>

<button onClick={()=>window.location.href="/register"}>
Register
</button>
</div>

</section>


{/* Stats */}

<section className="stats-section">

<h2>Our Achievements</h2>

<div className="stats-grid">

<div className="stat-card">
<h1>500+</h1>
<p>Happy Customers</p>
</div>

<div className="stat-card">
<h1>120+</h1>
<p>Professionals</p>
</div>

<div className="stat-card">
<h1>300+</h1>
<p>Services Completed</p>
</div>

<div className="stat-card">
<h1>24/7</h1>
<p>Support</p>
</div>

</div>

</section>


{/* Services */}

<section className="services-section">

<h2>Our Services</h2>

<div className="services-grid">

{services.map((s,i)=>(
<div key={i} className="service-card">

<img src={s.image} alt={s.name}/>

<h3>{s.name}</h3>

</div>
))}

</div>

</section>


{/* Why Choose */}

<section className="why-choose-section">

<h2>Why Choose Us</h2>

<div className="accordion">

{whyItems.map((item,i)=>(
<div
key={i}
className={`accordion-item ${activeIndex===i ? "active":""}`}
>

<div
className="accordion-title"
onClick={()=>toggleAccordion(i)}
>
{item.title}
</div>

<div className="accordion-content">
{item.content}
</div>

</div>
))}

</div>

</section>

</div>

);

};

export default Home;