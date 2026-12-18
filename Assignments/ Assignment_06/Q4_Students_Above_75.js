
// Q4. Students Scoring More Than 75 Marks

const students = require("./students");

// Filter students having marks greater than 75
const topStudents = students.filter(student => {
    return student.marks > 75;
});

console.log("========== Students Scoring Above 75 ==========");
console.log(topStudents);

