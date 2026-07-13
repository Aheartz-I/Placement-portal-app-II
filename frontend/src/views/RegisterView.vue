<template>

    <Navbar />

    <div class="container mt-5">

        <div class="card shadow p-4 mx-auto" style="max-width:700px;">

            <h2 class="text-center text-success mb-4">
                Register
            </h2>

            <div class="text-center mb-4">

                <div class="form-check form-check-inline">
                    <input
                        class="form-check-input"
                        type="radio"
                        value="student"
                        v-model="role"
                    />

                    <label class="form-check-label">
                        Student
                    </label>

                </div>

                <div class="form-check form-check-inline">
                    <input
                        class="form-check-input"
                        type="radio"
                        value="company"
                        v-model="role"
                    />

                    <label class="form-check-label">
                        Company
                    </label>
                    
                </div>

            </div>

            <div v-if="role == 'student'">

                <div class="row">

                    <div class="col-md-6 mb-3">
                        <input
                            class="form-control"
                            placeholder="Full Name"
                            v-model="student.full_name"
                        >
                    </div>

                    <div class="col-md-6 mb-3">
                        <input
                            class="form-control"
                            placeholder="Email"
                            v-model="student.email"
                        >
                    </div>

                    <div class="col-md-6 mb-3">
                        <input
                            type="password"
                            class="form-control"
                            placeholder="Password"
                            v-model="student.password"
                        >
                    </div>

                </div>

            </div>

            <div v-if="role == 'company'">

                <div class="row">

                    <div class="col-md-6 mb-3">
                        <input
                            class="form-control"
                            placeholder="Company Name"
                            v-model="company.company_name"
                        >
                    </div>

                    <div class="col-md-6 mb-3">
                        <input
                            class="form-control"
                            placeholder="Email"
                            v-model="company.email"
                        >
                    </div>

                    <div class="col-md-6 mb-3">
                        <input
                            type="password"
                            class="form-control"
                            placeholder="Password"
                            v-model="company.password"
                        >
                    </div>

                </div>

            </div>

            <button
                class="btn btn-success w-100"
                @click="register"
            >
                Register
            </button>

            <p class="text-center text-success mt-3">
                {{ message }}
            </p>

        </div>

    </div>

</template>

<script setup>


import Navbar from "../components/Navbar.vue";

import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../api/axios";

const router = useRouter();

const role = ref("student");

const message = ref("");

const student = ref({
    full_name: "",
    email: "",
    password: ""
});

const company = ref({
    company_name: "",
    email: "",
    password: ""
});


async function register() {

    try {

        if (role.value === "student") {

            const response = await api.post(
                "/auth/register/student",
                student.value
            );

            message.value = response.data.message;

        } else {

            const response = await api.post(
                "/auth/register/company",
                company.value
            );

            message.value = response.data.message;
        }

        setTimeout(() => {

            router.push("/login");

        }, 1500);

    } catch (error) {

        message.value = error.response.data.message;

    }

}
</script>