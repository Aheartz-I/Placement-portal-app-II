<template>

  <div>

    
    <nav class="navbar navbar-dark bg-dark">

      <div class="container justify-content-center">
        <span class="navbar-brand fs-2 fw-bold">
          PLACEMENT PORTAL SHELL 2026 -- V2
        </span>
      </div>
      
    </nav>

    
    <div class="container text-center mt-5">

      <h1 class="display-3 fw-bold">
        Welcome To
      </h1>

      <h2 class="display-4 text-primary fw-bold mt-3">
        Placement Portal Application -- V2
      </h2>

      <p class="lead mt-4">
        A platform connecting Students, Companies and the Institute
        for seamless campus recruitment.
      </p>

      <div class="mt-5">

        <router-link
          to="/login"
          class="btn btn-primary btn-lg me-3"
        >
          Login
        </router-link>

        <router-link
          to="/register"
          class="btn btn-success btn-lg"
        >
          Register
        </router-link>

      </div>

    </div>

  </div>
</template>

<script setup>
</script>