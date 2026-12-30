import Person from './components/Person';
import './App.css';

const courses = [
  { title: 'MERN Full Stack', duration: 80, fees: 14000 },
  { title: 'Java Full Stack', duration: 120, fees: 16000 },
  { title: 'Agentic AI', duration: 60, fees: 12000 },
  { title: 'Device Drivers', duration: 150, fees: 24000 },
];

export default function App() {
  return (
    <main className="app-container">
      <h1>Hello, React!</h1>
      <Person
        name="Nilesh Ghule"
        image="/favicon.svg"
        age={35}
        address="Pune & Karad"
        courses={courses}
      />
    </main>
  );
}
