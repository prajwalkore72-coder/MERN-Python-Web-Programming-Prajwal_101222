
// Q2. Display Name, Email and Course using map()

const students = require("./students");

// Extract name, email and course
const studentDetails = students.map(student => {
    return {
        name: student.name,
        email: student.email,
        course: student.course
    };
});

console.log("========== Student Details ==========");
console.log(studentDetails);
