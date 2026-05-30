// script.js

async function predictNews() {

    const newsText = document.getElementById("newsText").value;

    const resultDiv = document.getElementById("result");

    // ---------------------------------------------------
    // Empty Validation
    // ---------------------------------------------------

    if (newsText.trim() === "") {

        resultDiv.innerHTML =
        "⚠ Please enter news content";

        resultDiv.className = "fake";

        return;
    }

    // ---------------------------------------------------
    // Minimum Words Validation
    // ---------------------------------------------------

    if (newsText.split(" ").length < 8) {

        resultDiv.innerHTML =
        "⚠ Please enter a detailed news article";

        resultDiv.className = "fake";

        return;
    }

    // ---------------------------------------------------
    // Loading State
    // ---------------------------------------------------

    resultDiv.innerHTML =
    "🔍 Analyzing News...";

    resultDiv.style.color = "white";

    resultDiv.className = "";

    try {

        // ---------------------------------------------------
        // API Request
        // ---------------------------------------------------

        const response = await fetch(
            "http://localhost:5000/predict",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    text: newsText
                })
            }
        );

        // ---------------------------------------------------
        // Convert Response
        // ---------------------------------------------------

        const data = await response.json();

        // ---------------------------------------------------
        // Handle Backend Errors
        // ---------------------------------------------------

        if (data.error) {

            resultDiv.innerHTML =
            `❌ ${data.error}`;

            resultDiv.className = "fake";

            return;
        }

        // ---------------------------------------------------
        // Show Prediction
        // ---------------------------------------------------

        if (data.prediction === "REAL") {

            resultDiv.innerHTML =
                `✅ This News is REAL`;

            resultDiv.className = "real";
        }
        else {

            resultDiv.innerHTML =
                `❌ This News is FAKE`;

            resultDiv.className = "fake";
        }

    }

    catch (error) {

        console.error(error);

        resultDiv.innerHTML =
        "❌ Server Error — Make sure app.py is running on port 5000";

        resultDiv.className = "fake";
    }
}