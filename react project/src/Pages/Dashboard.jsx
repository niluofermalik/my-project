// import React, { useEffect, useState } from "react";
// import API from "../axios";

// const Dashboard = () => {
//   const [bookings, setBookings] = useState([]);

//   useEffect(() => {
//     API.get("bookings/history/")
//       .then((res) => setBookings(res.data));
//   }, []);

//   return (
//     <div>
//       <h2>Booking History</h2>

//       {bookings.map((b) => (
//         <div key={b.id}>
//           <h4>{b.service}</h4>
//           <p>{b.city}</p>
//           <p>{b.status}</p>
//         </div>
//       ))}
//     </div>
//   );
// };

// export default Dashboard;