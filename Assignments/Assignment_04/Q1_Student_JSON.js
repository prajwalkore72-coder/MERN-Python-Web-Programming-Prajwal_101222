
// Q1. Student Object and JSON Handling

// 1. Create a student object
const student = {
    studentId: 101,
    fullName: "Rahul Sharma",
    email: "rahul.sharma@example.com",
    course: "JavaScript Programming",
    marks: [78, 85, 92, 67, 88]
};

// 2. Convert student object into JSON string
const studentJSON = JSON.stringify(student, null, 4);

console.log("Student Object as JSON String:");
console.log(studentJSON);

// 3. Convert JSON string back into JavaScript object
const convertedStudent = JSON.parse(studentJSON);

console.log("\nJSON String converted back into Object:");
console.log(convertedStudent);
