import Course from "./Course";
import personImg from "../assets/react.svg";

export default function Person() {
  const name = "Nilesh Ghule";
  const age = 40;
  const addr = "Pune, Maharashtra";

  const courses = [
    { title: "MERN Full Stack", duration: 80, fees: 14000 },
    { title: "Java Full Stack", duration: 120, fees: 18000 },
    { title: "Agentic AI", duration: 60, fees: 12000 },
    { title: "Device Drivers", duration: 150, fees: 24000 },
  ];

  return (
    <div className="person-card">
      <img src={personImg} alt={name} width={120} />
      <h4>{name.toUpperCase()}</h4>
      <div>Age: {age + 1}</div>
      <div>Address: {addr}</div>

      <hr />

      <h5>Courses</h5>
      <div className="course-list">
        {courses.map((course) => (
          <Course key={course.title} info={course} />
        ))}
      </div>
    </div>
  );
}
