
// Q2. Student List Using Arrays

// 1. Create an array containing at least 4 student names
const students = ["Aarav", "Priya", "Rohan", "Sneha"];

// Print the original list
console.log("Original Student List:");
console.log(students);

// 2. Add a new student to the list
students.push("Ananya");

console.log("\nAfter Adding New Student:");
console.log(students);

// 3. Remove the first student from the list
students.shift();

console.log("\nAfter Removing First Student:");
console.log(students);

// 4. Print the total number of students
console.log("\nTotal Number of Students:");
console.log(students.length);

// 5. Display the last student in the list
console.log("\nLast Student in the List:");
console.log(students[students.length - 1]);
