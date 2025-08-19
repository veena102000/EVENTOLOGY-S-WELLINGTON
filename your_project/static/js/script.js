document.getElementById("contactForm").addEventListener("submit", async function(event) {
    event.preventDefault(); // Prevent page reload
   
    const formData = new FormData(event.target);
    const data = Object.fromEntries(formData.entries());


    try {
        // Send data to Flask backend
const response = await fetch("http://127.0.0.1:5000/send_mail", {
    method: "POST",
    body: formData
});
      if (!response.ok) {
         throw new Error(`Server error: ${response.status}`);
     }

     const result = await response.json();
     alert(result.message);
} catch (error) {
     console.error("Fetch Error:", error);
     alert("Could not connect to the server.");
}

});