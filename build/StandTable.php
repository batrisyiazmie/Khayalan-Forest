<!DOCTYPE html>
<html lang="en-US" dir="ltr">
<head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Stand Table</title>
    <link rel="apple-touch-icon" sizes="180x180" href="assets/img/favicons/apple-touch-icon.png">
    <link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicons/favicon-32x32.png">
    <link rel="icon" type="image/png" sizes="16x16" href="assets/img/favicons/favicon-16x16.png">
    <link rel="shortcut icon" type="image/x-icon" href="assets/img/favicons/favicon.ico">
    <link rel="manifest" href="assets/img/favicons/manifest.json">
    <meta name="msapplication-TileImage" content="assets/img/favicons/mstile-150x150.png">
    <meta name="theme-color" content="#ffffff">
    <link href="assets/css/theme.min.css" rel="stylesheet" />
    <style>
        .form-border {
            border: 2px solid #ccc;
            padding: 25px;
            border-radius: 8px;
            display: flex;
        }
        .nav-column {
            flex: 0.5;
            border-right: 2px solid #ccc;
            padding-right: 20px;
            font-size: 20px;
        }
        .form-column {
            flex: 3;
            padding-left: 20px;
            font-size: 18px;
        }
        .navbar-brand {
            display: flex;
            align-items: center;
            justify-content: center;
            padding-bottom: 2.5%;
            font-weight: bold;
            font-size: 45px;
        }
        .navbar-brand img {
            margin-right: 25px;
        }
        .navbar-light {
            background-color: transparent !important;
        }
        .nav-link.active {
            color: blueviolet;
            font-weight: bold;
        }
    </style>
</head>
<body>
<main class="main" id="top">
    <section class="py-5" id="invest">
        <div class="container">
            <div class="row justify-content-center">
                <div class="col-xl-12 mb-3">
                    <a class="navbar-brand" href="index.html">
                        <img src="assets/img/gallery/logo-icon.png" alt="" width="75" />
                        Khayalan Forest
                    </a>
                    <div class="form-border">
                        <div class="nav-column">
                            <nav class="navbar navbar-expand-lg navbar-light">
                                <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">
                                    <span class="navbar-toggler-icon"></span>
                                </button>
                                <div class="collapse navbar-collapse" id="navbarSupportedContent">
                                    <ul class="navbar-nav flex-column"><br>
                                        <li class="nav-item"><a class="nav-link" href="CreateForest.html">Create Forest</a></li><br>
                                        <li class="nav-item"><a class="nav-link" href="VolumeCalculator.html">Tree Volume Calculator</a></li><br>
                                        <li class="nav-item"><a class="nav-link" href="DamageCalculator.html">Tree Damage Calculator</a></li><br>
                                        <li class="nav-item"><a class="nav-link" href="StandTable.php">Stand Table</a></li><br>
                                    </ul>
                                </div>
                            </nav>
                        </div>
                        <div class="form-column"><br>
                            <h5 class="fw-bold fs-3 fs-lg-5 lh-sm mb-3">Stand Table</h5><br>      
                            <table border="1">
                                <thead>
                                    <tr>
                                        <th>Species</th>
                                        <th>Total TreeNum</th>
                                        <th>Total Prod</th>
                                        <th>Total StemDamage</th>
                                        <th>Total CrownDamage</th>
                                        <th>Total GrowthV30</th>
                                        <th>Total GrowthD30</th>
                                    </tr>
                                </thead>
                                <tbody>
                                <?php
                                    // Enable error reporting
                                    error_reporting(E_ALL);
                                    ini_set('display_errors', 1);

                                    // Connect to database
                                    $servername = "localhost";
                                    $username = "root";
                                    $password = "";
                                    $dbname = "khayalan_forest";

                                    $conn = new mysqli($servername, $username, $password, $dbname);
                                    if ($conn->connect_error) {
                                        die("Connection failed: " . $conn->connect_error);
                                    }

                                    // Fetch data from database and calculate totals per species
                                    $sql = "SELECT Species, 
                                                ROUND(SUM(TreeNum), 2) AS TotalTreeNum, 
                                                ROUND(SUM(Prod), 2) AS TotalProd, 
                                                ROUND(SUM(StemDamage), 2) AS TotalStemDamage, 
                                                ROUND(SUM(CrownDamage), 2) AS TotalCrownDamage, 
                                                ROUND(SUM(GrowthV30), 2) AS TotalGrowthV30, 
                                                ROUND(SUM(GrowthD30), 2) AS TotalGrowthD30 
                                            FROM trees 
                                            WHERE Diameter >= 45 
                                            GROUP BY Species";

                                    $result = $conn->query($sql);

                                    if ($result === FALSE) {
                                        echo "<tr><td colspan='7'>Error: " . $conn->error . "</td></tr>";
                                    } else if ($result->num_rows > 0) {
                                        // Output data of each row
                                        while ($row = $result->fetch_assoc()) {
                                            echo "<tr>
                                                    <td>" . $row["Species"] . "</td>
                                                    <td>" . ($row["TotalTreeNum"] !== NULL ? number_format($row["TotalTreeNum"], 2) : 'NULL') . "</td>
                                                    <td>" . ($row["TotalProd"] !== NULL ? number_format($row["TotalProd"], 2) : 'NULL') . "</td>
                                                    <td>" . ($row["TotalStemDamage"] !== NULL ? number_format($row["TotalStemDamage"], 2) : 'NULL') . "</td>
                                                    <td>" . ($row["TotalCrownDamage"] !== NULL ? number_format($row["TotalCrownDamage"], 2) : 'NULL') . "</td>
                                                    <td>" . ($row["TotalGrowthV30"] !== NULL ? number_format($row["TotalGrowthV30"], 2) : 'NULL') . "</td>
                                                    <td>" . ($row["TotalGrowthD30"] !== NULL ? number_format($row["TotalGrowthD30"], 2) : 'NULL') . "</td>
                                                </tr>";
                                        }
                                    } else {
                                        echo "<tr><td colspan='7'>No data available</td></tr>";
                                    }

                                    $conn->close();
                                    ?>

                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
</main>          

<script src="vendors/@popperjs/popper.min.js"></script>
<script src="vendors/bootstrap/bootstrap.min.js"></script>
<script src="vendors/is/is.min.js"></script>
<script src="https://polyfill.io/v3/polyfill.min.js?features=window.scroll"></script>
<script src="assets/js/theme.js"></script>
<script src="https://cdn.jsdelivr.net/npm/sweetalert2@11"></script>

<link href="https://fonts.googleapis.com/css2?family=Chivo:wght@300;400;700;900&amp;display=swap" rel="stylesheet">
<script>
  document.addEventListener("DOMContentLoaded", function() {
      var links = document.querySelectorAll('.navbar-nav .nav-link');
      var currentUrl = window.location.pathname;
      links.forEach(function(link) {
          var linkHref = link.getAttribute('href');
          if (currentUrl.endsWith(linkHref)) {
              link.classList.add('active'); // Add 'active' class to the current active link
          }
      });
  });
</script>  
</body>
</html>