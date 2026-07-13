<template>

<Navbar />

  <div class="vh-100 d-flex justify-content-center align-items-center bg-light">

    <div class="card shadow p-4" style="width: 430px;">

      <h2 class="text-center fw-bold text-primary">
        Placement Portal
      </h2>

      <p class="text-center text-muted mb-4">
        Login to continue
      </p>

      <div class="mb-3">
        <label class="form-label">Email</label>

        <input
          type="email"
          class="form-control"
          v-model="email"
          placeholder="Enter your email"
        >
      </div>

      <div class="mb-3">
        <label class="form-label">Password</label>

        <input
          type="password"
          class="form-control"
          v-model="password"
          placeholder="Enter your password"
        >
      </div>

      <button
        class="btn btn-primary w-100"
        @click="login"
      >
        Login
      </button>

      <p
        class="text-danger text-center mt-3"
        v-if="message"
      >
        {{ message }}
      </p>

      <hr>

      <p class="text-center">
        Don't have an account?
      </p>

      <button
        class="btn btn-success w-100"
        @click="router.push('/register')"
      >
        Register
      </button>

    </div>

  </div>
  
</template>



<script setup>

import Navbar from "../components/Navbar.vue";

import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../api/axios";

const email = ref("");
const password = ref("");
const message = ref("");

const router = useRouter();

async function login() {

    try {

        const response = await api.post("/auth/login", {

            email: email.value,
            password: password.value

        });

        message.value = response.data.message;

        if (response.data.dashboard === "admin") {

            router.push("/admin/dashboard");

        }

        else if (response.data.dashboard === "company") {

            router.push("/company/dashboard");

        }

        else if (response.data.dashboard === "student") {

            router.push("/student/dashboard");

        }

    }

    catch(error){

        message.value = error.response?.data?.message || "Login failed";

    }

}

</script>