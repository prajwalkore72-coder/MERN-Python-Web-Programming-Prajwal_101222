
// Q1. Display All Student Records

const students = require("./students");

// Display all student records
console.log("========== All Student Records ==========");

students.forEach(student => {
    console.log(student);
});
