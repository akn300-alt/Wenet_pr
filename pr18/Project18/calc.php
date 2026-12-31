<?php
// Get values via URL
$x1 = isset($_GET['x1']) ? $_GET['x1'] : null;
$y1 = isset($_GET['y1']) ? $_GET['y1'] : null;
$x2 = isset($_GET['x2']) ? $_GET['x2'] : null;
$y2 = isset($_GET['y2']) ? $_GET['y2'] : null;

// Check if all values are provided or not
if ($x1 !== null && $y1 !== null && $x2 !== null && $y2 !== null) {
    
    // 1. Calculate differences
    $diffX = $x2 - $x1;
    $diffY = $y2 - $y1;

    // 2. Calculate square of differences
    $sqDiffX = pow($diffX, 2);
    $sqDiffY = pow($diffY, 2);

    // 3. Sum of squares
    $sumOfSquares = $sqDiffX + $sqDiffY;

    // 4. Calculate final radical (distance)
    $distance = sqrt($sumOfSquares);

    // Display full calculation report
    echo "--- Calculation Report ---<br>";
    echo "Point 1: ($x1, $y1)<br>";
    echo "Point 2: ($x2, $y2)<br>";
    echo "-------------------------<br>";
    echo "Step 1 (Differences): Δx = $diffX, Δy = $diffY<br>";
    echo "Step 2 (Squares): (Δx)² = $sqDiffX, (Δy)² = $sqDiffY<br>";
    echo "Step 3 (Sum): $sqDiffX + $sqDiffY = $sumOfSquares<br>";
    echo "-------------------------<br>";
    echo "<b>Final Distance: " . $distance . "</b>";

} else {
    // Error message if parameters are not sent
    echo "Error: Missing coordinates!<br>";
    echo "Usage: calc.php?x1=0&y1=0&x2=3&y2=4";
}
?>
