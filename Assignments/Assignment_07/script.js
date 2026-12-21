
// Assignment 7 - JavaScript DOM
// Q3 to Q8

// Q3. Select main heading using getElementById()

const heading = document.getElementById("mainHeading");

console.log("Q3. Main Heading:");
console.log(heading);


// Q4. Select all course rows using getElementsByClassName()

const courseRows = document.getElementsByClassName("course");

console.log("\nQ4. All Course Rows:");

for (let i = 0; i < courseRows.length; i++) {
    console.log(courseRows[i]);
}


// Q5. Select all table rows using getElementsByTagName()

const allRows = document.getElementsByTagName("tr");

console.log("\nQ5. All Table Rows:");

for (let i = 0; i < allRows.length; i++) {
    console.log(allRows[i]);
}


// Q6. Perform operations using querySelector()

// Select main heading using ID
const selectedHeading = document.querySelector("#mainHeading");

// Select first course row using class name
const firstCourse = document.querySelector(".course");

// Select course table using tag name
const selectedTable = document.querySelector("table");

console.log("\nQ6. Selected Elements:");

console.log("Main Heading:");
console.log(selectedHeading);

console.log("First Course Row:");
console.log(firstCourse);

console.log("Course Table:");
console.log(selectedTable);


// Q7. Change main heading using innerText

heading.innerText = "Sunbeam Academic Management System";

console.log("\nQ7. Updated Main Heading:");
console.log(heading.innerText);


// Q8. Modify subheading using innerHTML

const subHeading = document.getElementById("subHeading");

subHeading.innerHTML = "<b>Available Courses at Sunbeam Infotech</b>";

console.log("\nQ8. Updated Subheading:");
console.log(subHeading.innerHTML);
