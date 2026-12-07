
// Show selected Use Case
function showUseCase(useCase) {

    const usecases = document.querySelectorAll(".usecase");

    usecases.forEach(section => {
        section.style.display = "none";
    });

    document.getElementById(useCase).style.display = "block";
}

// Display Use Case 2 by default
showUseCase("uc2");


// Use Case 2 - Exploratory Analysis

// Crime Count by Year
new Chart(document.getElementById("uc2YearChart"), {

    type: "line",

    data: {
        labels: uc2YearData.map(row => row.year),

        datasets: [{
            label: "No. of Crimes",
            data: uc2YearData.map(row => row.count_crime),
            borderWidth: 2,
            tension: 0.3
        }]
    },

    options: {
        responsive: true,

        scales: {
            y: {
                beginAtZero: true
            }
        }
    }

});


// Top 10 Crime Categories
new Chart(document.getElementById("uc2CategoryChart"), {

    type: "bar",

    data: {
        labels: uc2CategoryData.map(row => row.primary_type),

        datasets: [{
            label: "No. of Crimes",
            data: uc2CategoryData.map(row => row.count_crime),
            borderWidth: 1
        }]
    },

    options: {
        responsive: true,
        indexAxis: "y",

        scales: {
            x: {
                beginAtZero: true
            }
        }
    }

});


// Use Case 3 - Statistical Analysis

// Crime Frequency by Hour
new Chart(document.getElementById("uc3HourChart"), {

    type: "line",

    data: {
        labels: uc3HourData.map(row => row.hour),

        datasets: [{
            label: "No. of Crimes",
            data: uc3HourData.map(row => row.count_crime),
            borderWidth: 2,
            tension: 0.3
        }]
    },

    options: {
        responsive: true,

        scales: {
            y: {
                beginAtZero: true
            },

            x: {
                title: {
                    display: true,
                    text: "Hour of Day"
                }
            }
        }
    }

});


// Top 10 Community Areas
new Chart(document.getElementById("uc3CommunityChart"), {

    type: "bar",

    data: {
        labels: uc3CommunityData.map(row => row.community_area),

        datasets: [{
            label: "No. of Crimes",
            data: uc3CommunityData.map(row => row.count_crime),
            borderWidth: 1
        }]
    },

    options: {
        responsive: true,
        indexAxis: "y",

        scales: {
            x: {
                beginAtZero: true
            }
        }
    }

});


// Use Case 4 - SQL Reporting

// Yearly Crime Summary
new Chart(document.getElementById("uc4YearChart"), {

    type: "bar",

    data: {
        labels: uc4YearData.map(row => row.year),

        datasets: [{
            label: "Crime Count",
            data: uc4YearData.map(row => row.count_crime),
            borderWidth: 1
        }]
    },

    options: {
        responsive: true,

        scales: {
            y: {
                beginAtZero: true
            }
        }
    }

});


// Crime Category Summary
new Chart(document.getElementById("uc4CategoryChart"), {

    type: "bar",

    data: {
        labels: uc4CategoryData.map(row => row.primary_type),

        datasets: [{
            label: "Crime Count",
            data: uc4CategoryData.map(row => row.count_crime),
            borderWidth: 1
        }]
    },

    options: {
        responsive: true,
        indexAxis: "y",

        scales: {
            x: {
                beginAtZero: true
            }
        }
    }

});
