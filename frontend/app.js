function fetchWeather() {
    const city = document.getElementById("city").value;
    const weatherInfo = document.getElementById("weather-info");
    const loading = document.getElementById("loading");
    const errorDiv = document.getElementById("error");

    weatherInfo.style.display = "none";
    loading.style.display = "block";
    errorDiv.style.display = "none";

    fetch("http://127.0.0.1:8000/weather", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ city: city })
    })
    .then(response => response.json())
    .then(data => {
        loading.style.display = "none";
        if (data.detail) {
            errorDiv.textContent = data.detail;
            errorDiv.style.display = "block";
        } else {
            document.getElementById("city-name").textContent = city;
            document.getElementById("weather-icon").src = data.icon_url;
            document.getElementById("temperature").textContent = `Temperature: ${data.temperature}°C`;
            document.getElementById("humidity").textContent = `Humidity: ${data.humidity}%`;
            document.getElementById("description").textContent = `Description: ${data.description}`;
            document.getElementById("wind-speed").textContent = `Wind Speed: ${data.wind_speed} m/s`;

            weatherInfo.style.display = "block";
        }
    })
    .catch(error => {
        loading.style.display = "none";
        errorDiv.textContent = "An error occurred. Please try again later.";
        errorDiv.style.display = "block";
    });
}
