
// Q7. Display Student Names in Uppercase

const students = require("./students");

// Convert student names into uppercase
const uppercaseNames = students.map(student => {
    return student.name.toUpperCase();
});

console.log("========== Student Names in Uppercase ==========");
console.log(uppercaseNames);
