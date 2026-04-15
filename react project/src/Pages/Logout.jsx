import React, { useEffect } from "react";
import axios from "axios";

function Logout() {
  useEffect(() => {
    const refresh = localStorage.getItem("refresh");

    if (refresh) {
      axios.post("http://127.0.0.1:8000/api/accounts/logout/", { refresh })
        .then(() => {
          localStorage.removeItem("token");
          localStorage.removeItem("refresh");
          localStorage.removeItem("role");
          window.location.href = "/login";
        })
        .catch(() => {
          localStorage.removeItem("token");
          localStorage.removeItem("refresh");
          localStorage.removeItem("role");
          window.location.href = "/login";
        });
    } else {
      localStorage.removeItem("token");
      localStorage.removeItem("role");
      window.location.href = "/login";
    }
  }, []);

  return (
    <div style={{textAlign: "center", marginTop: "50px"}}>
      <h2>Logging out...</h2>
    </div>
  );
}

export default Logout;