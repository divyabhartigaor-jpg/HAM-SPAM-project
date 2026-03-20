async function predictMessage() {
const message = document.getElementById("message").value.trim();


if (!message) {
    alert("Please enter a message");
    return;
}

// Show loading state
document.getElementById("result").innerText = "Checking...";
document.getElementById("confidence").innerText = "";

try {
    const response = await fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: message })
    });

    const data = await response.json();

    // Display result
    document.getElementById("result").innerText = "Result: " + data.result;
    document.getElementById("confidence").innerText =
        "Confidence: " + data.confidence + "%";

} catch (error) {
    document.getElementById("result").innerText = "Error connecting to server";
    document.getElementById("confidence").innerText = "";
    console.error(error);
}


}
