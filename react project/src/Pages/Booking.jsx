// import React, { useState, useEffect } from "react";
// import API from "../axios";

// const BookingForm = () => {

// const token = localStorage.getItem("token")

// const [services,setServices] = useState([])
// const [showForm,setShowForm] = useState(false)

// const [formData,setFormData] = useState({
// service:"",
// address:"",
// city:"",
// pincode:""
// })

// const [errors,setErrors] = useState({})

// useEffect(()=>{

// API.get("services/")
// .then(res=>{
// setServices(res.data.services)
// })

// },[])

// const handleChange = (e)=>{

// setFormData({
// ...formData,
// [e.target.name]:e.target.value
// })

// setErrors({
// ...errors,
// [e.target.name]:""
// })

// }

// const validate = ()=>{

// const errors = {}

// if(!formData.service) errors.service="Service required"
// if(!formData.address) errors.address="Address required"
// if(!formData.city) errors.city="City required"
// if(!formData.pincode) errors.pincode="Pincode required"

// if(formData.pincode && formData.pincode.length !==6){
// errors.pincode="Invalid pincode"
// }

// return errors

// }

// const handleSubmit = async(e)=>{

// e.preventDefault()

// if(!token){
// alert("Please login first to book service")
// return
// }

// const validationErrors = validate()

// if(Object.keys(validationErrors).length>0){
// setErrors(validationErrors)
// return
// }

// await API.post("bookings/book/",formData)

// alert("Service Booked Successfully")

// setFormData({
// service:"",
// address:"",
// city:"",
// pincode:""
// })

// setShowForm(false)

// }

// return(

// <div style={{
// maxWidth:"500px",
// margin:"50px auto",
// padding:"20px",
// border:"1px solid #ccc",
// borderRadius:"10px",
// boxShadow:"0 4px 15px rgba(0,0,0,0.08)"
// }}>

// {!showForm && (

// <div style={{textAlign:"center"}}>

// <p>Book your home service easily</p>

// <button

// onClick={()=>{

// if(!token){
// alert("Please login first")
// }else{
// setShowForm(true)
// }

// }}

// style={{
// padding:"10px 20px",
// background:"#0077b6",
// color:"#fff",
// border:"none",
// borderRadius:"5px"
// }}

// >

// Book Now

// </button>

// </div>

// )}

// {showForm && (

// <form
// onSubmit={handleSubmit}
// style={{
// display:"flex",
// flexDirection:"column",
// gap:"15px"
// }}
// >

// {/* Service */}

// <div>

// <label>Service</label>

// <select
// name="service"
// value={formData.service}
// onChange={handleChange}
// >

// <option value="">Select Service</option>

// {services.map(service=>(
// <option key={service.id} value={service.id}>
// {service.name}
// </option>
// ))}

// </select>

// {errors.service && (
// <p style={{color:"red"}}>{errors.service}</p>
// )}

// </div>


// {/* Address */}

// <div>

// <label>Address</label>

// <input
// type="text"
// name="address"
// value={formData.address}
// onChange={handleChange}
// />

// {errors.address && (
// <p style={{color:"red"}}>{errors.address}</p>
// )}

// </div>


// {/* City */}

// <div>

// <label>City</label>

// <input
// type="text"
// name="city"
// value={formData.city}
// onChange={handleChange}
// />

// {errors.city && (
// <p style={{color:"red"}}>{errors.city}</p>
// )}

// </div>


// {/* Pincode */}

// <div>

// <label>Pincode</label>

// <input
// type="text"
// name="pincode"
// value={formData.pincode}
// onChange={handleChange}
// />

// {errors.pincode && (
// <p style={{color:"red"}}>{errors.pincode}</p>
// )}

// </div>


// <button

// type="submit"

// style={{
// padding:"10px",
// background:"#0077b6",
// color:"white",
// border:"none",
// borderRadius:"5px"
// }}

// >

// Book Service

// </button>

// </form>

// )}

// </div>

// )

// }

// export default BookingForm