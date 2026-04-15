
import React, { useState } from "react";
import axios from "axios";
import "./register.css";

function Register() {

const [formData, setFormData] = useState({
username: "",
email: "",
password: "",
role: "customer"
});

const [message, setMessage] = useState("");
const [error, setError] = useState("");

const handleChange = (e) => {
setFormData({
...formData,
[e.target.name]: e.target.value
});
};

const handleRegister = async (e) => {
e.preventDefault();

try {

const res = await axios.post(
"http://127.0.0.1:8000/api/accounts/register/",
formData
);

setMessage("Registered Successfully");
setError("");

} catch (err) {

setError(
Object.values(err.response.data).join("\n")
);

}

};

return (

<div className="auth-container">

<form onSubmit={handleRegister} className="auth-form">

<h2>Register</h2>

<input
type="text"
name="username"
placeholder="Username"
onChange={handleChange}
required
/>

<input
type="email"
name="email"
placeholder="Email"
onChange={handleChange}
required
/>

<input
type="password"
name="password"
placeholder="Password"
onChange={handleChange}
required
/>

<select
name="role"
onChange={handleChange}
>

<option value="customer">
Customer
</option>

<option value="admin">
Admin
</option>

</select>

{message && <p className="success">{message}</p>}
{error && <p className="error">{error}</p>}

<button type="submit">
Register
</button>

</form>

</div>

);

}

export default Register;
