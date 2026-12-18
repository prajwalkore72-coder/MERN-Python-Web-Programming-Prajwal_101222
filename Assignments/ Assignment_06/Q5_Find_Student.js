
// Q5. Find Student with ID 3

const students = require("./students");

// Find student whose ID is 3
const foundStudent = students.find(student => {
    return student.id === 3;
});

console.log("========== Student with ID 3 ==========");
console.log(foundStudent);
