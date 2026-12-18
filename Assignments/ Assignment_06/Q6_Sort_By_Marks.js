
// Q6. Sort Students by Marks in Descending Order

const students = require("./students");

// Sort students from highest marks to lowest marks
const sortedStudents = [...students].sort((a, b) => {
    return b.marks - a.marks;
});

console.log("========== Students Sorted by Marks ==========");
console.log(sortedStudents);
