
// Q3. Display Students Enrolled in MERN Stack

const students = require("./students");

// Filter MERN Stack students
const mernStudents = students.filter(student => {
    return student.course === "MERN Stack";
});

console.log("========== MERN Stack Students ==========");
console.log(mernStudents);
