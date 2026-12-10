# Ex08 CAMU Schedule using Bootstrap
## Date:10/12/26

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the ```<head>``` section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :
```
home.html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>CAMU Schedule</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">

  <!-- Navigation Bar -->
  <nav class="navbar navbar-dark bg-primary bg-gradient shadow sticky-top">
    <div class="container-fluid px-4">
      <span class="navbar-brand mb-0 h1 fw-bold">CAMU Schedule</span>
      <span class="badge text-bg-light">Semester 1</span>
    </div>
  </nav>

  <main class="container-fluid px-3 px-md-4 my-4">

    <!-- Hero Banner -->
    <div class="p-4 p-md-5 mb-4 bg-primary bg-gradient text-white text-center rounded-4 shadow">
      <h1 class="display-6 fw-bold mb-1">SAVEETHA ENGINEERING COLLEGE</h1>
      <p class="lead mb-0">Weekly Slot Time Table</p>
    </div>

    <!-- Student Info Cards -->
    <div class="row g-3 mb-4 text-center">
      <div class="col-12 col-md-4">
        <div class="card border-0 shadow-sm h-100">
          <div class="card-body">
            <p class="text-body-secondary small mb-1">STUDENT NAME</p>
            <h5 class="card-title fw-bold mb-0">VISHWA K</h5>
          </div>
        </div>
      </div>
      <div class="col-12 col-md-4">
        <div class="card border-0 shadow-sm h-100">
          <div class="card-body">
            <p class="text-body-secondary small mb-1">REGISTER NO.</p>
            <h5 class="card-title fw-bold mb-0">26010719</h5>
          </div>
        </div>
      </div>
      <div class="col-12 col-md-4">
        <div class="card border-0 shadow-sm h-100">
          <div class="card-body">
            <p class="text-body-secondary small mb-1">DEPARTMENT</p>
            <h5 class="card-title fw-bold mb-0">Computer Science Engineering</h5>
          </div>
        </div>
      </div>
    </div>

    <!-- Timetable Card -->
    <div class="card border-0 shadow rounded-4 mb-4">
      <div class="card-header bg-dark text-white fw-bold rounded-top-4 py-3">
        Class Timetable
      </div>
      <div class="card-body p-2 p-md-3">

        <div class="table-responsive">
          <table class="table table-bordered table-hover text-center align-middle mb-0">
            <thead class="table-dark">
              <tr>
                <th>Day/Time</th>
                <th>Sunday</th>
                <th>Monday</th>
                <th>Tuesday</th>
                <th>Wednesday</th>
                <th>Thursday</th>
                <th>Friday</th>
                <th>Saturday</th>
              </tr>
            </thead>
            <tbody class="small fw-semibold">

              <tr>
                <th class="table-dark text-nowrap">8-10 AM</th>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
                <td class="text-bg-danger">FWAD</td>
                <td class="text-bg-warning">COMMUNICATIVE ENGLISH</td>
                <td class="text-bg-danger">FWAD</td>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
              </tr>

              <tr>
                <th class="table-dark text-nowrap">10 AM-12 PM</th>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
                <td class="text-bg-primary">CALCULUS AND MATRIX ALGEBRA</td>
                <td class="text-bg-success">PYTHON PROGRAMMING</td>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
                <td class="text-bg-success">PYTHON PROGRAMMING</td>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
                <td class="text-bg-success">PYTHON PROGRAMMING</td>
              </tr>

              <tr>
                <th class="table-dark text-nowrap">12-1 PM</th>
                <td colspan="7" class="bg-warning-subtle text-warning-emphasis fw-bold py-3">LUNCH BREAK</td>
              </tr>

              <tr>
                <th class="table-dark text-nowrap">1-3 PM</th>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
                <td class="text-bg-primary">CALCULUS AND MATRIX ALGEBRA</td>
                <td class="text-bg-secondary">MENTOR MEET</td>
                <td class="text-bg-info">CAREER DEVELOPMENT SKILLS</td>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
                <td class="text-bg-warning">COMMUNICATIVE ENGLISH</td>
              </tr>

              <tr>
                <th class="table-dark text-nowrap">3-5 PM</th>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
                <td class="bg-danger-subtle text-danger-emphasis">FUNDAMENTALS OF WEB APPLICATION DEVELOPMENT</td>
                <td class="bg-light text-body-secondary">FREE SLOT</td>
                <td class="text-bg-dark">ENGINEERING MECHANICS AND PRODUCT DEVELOPMENT</td>
                <td class="text-bg-dark">ENGINEERING MECHANICS AND PRODUCT DEVELOPMENT</td>
                <td class="bg-primary-subtle text-primary-emphasis">ENGINEERING DESIGN AND MODELLING</td>
                <td class="bg-primary-subtle text-primary-emphasis">ENGINEERING DESIGN AND MODELLING</td>
              </tr>

            </tbody>
          </table>
        </div>

        <!-- Legend -->
        <div class="d-flex flex-wrap gap-2 justify-content-center mt-3">
          <span class="badge text-bg-primary">Calculus</span>
          <span class="badge text-bg-success">Python</span>
          <span class="badge text-bg-danger">FWAD</span>
          <span class="badge text-bg-warning">English</span>
          <span class="badge text-bg-secondary">Mentor Meet</span>
          <span class="badge text-bg-info">Career Skills</span>
          <span class="badge text-bg-dark">Mechanics</span>
          <span class="badge bg-primary-subtle text-primary-emphasis">Design</span>
          <span class="badge bg-light text-body-secondary border">Free Slot</span>
        </div>

      </div>
    </div>

    <!-- Subject Details -->
    <h4 class="text-center fw-bold mb-3">Subject Details</h4>
    <div class="row g-3">

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm border-0 border-start border-5 border-primary h-100">
          <div class="card-body">
            <span class="badge text-bg-primary mb-2">1</span>
            <h6 class="card-title mb-0">Calculus and Matrix Algebra</h6>
          </div>
        </div>
      </div>

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm border-0 border-start border-5 border-success h-100">
          <div class="card-body">
            <span class="badge text-bg-success mb-2">2</span>
            <h6 class="card-title mb-0">Python Programming</h6>
          </div>
        </div>
      </div>

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm border-0 border-start border-5 border-danger h-100">
          <div class="card-body">
            <span class="badge text-bg-danger mb-2">3</span>
            <h6 class="card-title mb-0">Fundamentals of Web Application Development</h6>
          </div>
        </div>
      </div>

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm border-0 border-start border-5 border-secondary h-100">
          <div class="card-body">
            <span class="badge text-bg-secondary mb-2">4</span>
            <h6 class="card-title mb-0">Mentor Meet</h6>
          </div>
        </div>
      </div>

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm border-0 border-start border-5 border-info h-100">
          <div class="card-body">
            <span class="badge text-bg-info mb-2">5</span>
            <h6 class="card-title mb-0">Career Development Skills</h6>
          </div>
        </div>
      </div>

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm border-0 border-start border-5 border-warning h-100">
          <div class="card-body">
            <span class="badge text-bg-warning mb-2">6</span>
            <h6 class="card-title mb-0">Communicative English</h6>
          </div>
        </div>
      </div>

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm border-0 border-start border-5 border-dark h-100">
          <div class="card-body">
            <span class="badge text-bg-dark mb-2">7</span>
            <h6 class="card-title mb-0">Engineering Mechanics and Product Development</h6>
          </div>
        </div>
      </div>

      <div class="col-12 col-sm-6 col-lg-3">
        <div class="card shadow-sm border-0 border-start border-5 border-primary-subtle h-100">
          <div class="card-body">
            <span class="badge bg-primary-subtle text-primary-emphasis mb-2">8</span>
            <h6 class="card-title mb-0">Engineering Design and Modelling</h6>
          </div>
        </div>
      </div>

    </div>
  </main>

  <!-- Footer -->
  <footer class="bg-dark bg-gradient text-white text-center py-3 mt-5">
    <p class="mb-0">Created by <strong>Vishwa K</strong> | CAMU Schedule</p>
  </footer>

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>

```


## OUTPUT:

![alt text](<Screenshot (25).png>)
![alt text](<Screenshot 2026-12-10 155940.png>)

## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
