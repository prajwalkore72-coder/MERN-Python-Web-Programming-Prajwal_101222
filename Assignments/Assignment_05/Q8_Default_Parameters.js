
// Q8. Default Parameters

// Function to calculate area of a circle
function calculateArea(radius = 1) {
    return Math.PI * radius * radius;
}

// Call function without passing radius
console.log("Area with Default Radius:", calculateArea());

// Call function with radius 5
console.log("Area with Radius 5:", calculateArea(5));

// Call function with radius 7
console.log("Area with Radius 7:", calculateArea(7));
