document.getElementById("loginForm").addEventListener("submit", function(event){
    event.preventDefault();

    var regno = document.getElementById("regno").value;
    var password = document.getElementById("password").value;

    if(regno === "" || password === ""){
        alert("Please fill in both Registration Number and Password.");
    } else {
        // Frontend sends request to Python backend
        fetch(`/login?regno=${regno}&password=${password}`)
        .then(response => response.json())
        .then(data => {
            if(data.success){
                document.getElementById("loginForm").style.display = "none";
                document.getElementById("result").style.display = "block";

                document.getElementById("studentName").innerText = "Name: " + data.name;
                document.getElementById("marks").innerText = `Physics: ${data.physics}, Chemistry: ${data.chemistry}, Maths: ${data.maths}, ICT: ${data.ict}, English: ${data.english}`;
                document.getElementById("total").innerText = "Total: " + data.total;
                document.getElementById("percentage").innerText = "Percentage: " + data.percentage + "%";
                document.getElementById("grade").innerText = "Grade: " + data.grade;
                document.getElementById("resultStatus").innerText = "Result: " + data.result;
                document.getElementById("message").innerText = data.message;
            } else {
                alert("Invalid login. Try again!");
            }
        });
    }
});
