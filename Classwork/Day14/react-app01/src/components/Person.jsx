import Course from './Course';

export default function Person({ name, image, age, address, courses = [] }) {
  return (
    <section className="person-card">
      {image && <img src={image} alt={name} width={120} />}
      <h4>{name.toUpperCase()}</h4>
      <div>Age: {age + 1}</div>
      <div>Address: {address}</div>
      <hr />
      {courses.map((course) => (
        <Course
          key={course.title}
          title={course.title}
          duration={course.duration}
          fees={course.fees}
        />
      ))}
    </section>
  );
}
