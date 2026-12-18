
// Q3. Marks Processing Using Array Methods

// Given marks array
let marks = [35, 67, 82, 49, 90, 58];

console.log("Original Marks:");
console.log(marks);

// 1. Create a new array containing passed marks (marks >= 50)
const passedMarks = marks.filter(mark => mark >= 50);

console.log("\nMarks of Students Who Passed:");
console.log(passedMarks);

// 2. Create a new array converting marks into percentage format
const percentageMarks = marks.map(mark => mark + "%");

console.log("\nMarks Converted into Percentage:");
console.log(percentageMarks);

// 3. Check whether any student scored above 85
const result = marks.some(mark => mark > 85);

console.log("\nAny Student Scored Above 85?");
console.log(result);
