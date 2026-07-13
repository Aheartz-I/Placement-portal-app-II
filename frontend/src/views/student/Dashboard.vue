<template>

<Navbar />


<div class="container mt-4">

    <div class="d-flex justify-content-between align-items-center mb-4">

        <div>

            <h1 class="fw-bold">
                Welcome, {{ studentName }}
            </h1>

            <br>

            <p class="text-muted mb-1">
                Student Dashboard
            </p>

            <small class="text-secondary">

                <b>Branch:</b> {{ branch }}

                <br>

                <b>CGPA:</b> {{ cgpa }}

                <br>

                <b>Skills:</b> {{ skills }}

            </small>

        </div>

        <button
            class="btn btn-danger"
            @click="logout"
        >
            Logout
        </button>

    </div>

    <button
    class="btn btn-primary me-2"
    @click="editProfile">

    Edit Profile

    </button>

    <br><br>

    <div class="card mb-4">

        <div class="card-header">

            Available Jobs

        </div>

        <input
            class="form-control mb-3"
            placeholder="Search Placement Drives..."
            v-model="keyword"
            @input="searchJobs"
        />

        <div class="card-body">

            <table class="table table-bordered">

                <thead>

                    <tr>

                        <th>Drive Name</th>
                        <th>Job Title</th>
                        <th>Company</th>
                        <th>Deadline</th>
                        <th>Location</th>
                        <th>Salary</th>
                        <th>Action</th>

                    </tr>

                </thead>

                <tbody>

                    <tr
                        v-for="job in jobs"
                        :key="job.id"
                    >

                        <td>{{ job.drive_name }}</td>
                        <td>{{ job.title }}</td>
                        <td>{{ job.company }}</td>
                        <td>{{ job.deadline }}</td>
                        <td>{{ job.location }}</td>
                        <td>{{ job.salary }}</td>

                        <td>

                            <button
                                class="btn btn-success btn-sm"
                                @click="applyJob(job.id)"
                            >
                                Apply
                            </button>

                        </td>

                    </tr>

                </tbody>

            </table>

        </div>

    </div>

    <div class="card">

        <div class="card-header">

            My Applications

        </div>

        <div class="card-header">

            <button
                class="btn btn-success me-2"
                @click="exportCSV"
            >
                Export My Applications
            </button>
        
        </div>

        <div class="card-body">

            <table class="table table-bordered">

                <thead>

                    <tr>

                        <th>Drive Name</th>
                        <th>Company</th>
                        <th>Applied On</th>
                        <th>Status</th>

                    </tr>

                </thead>

                <tbody>

                    <tr
                        v-for="application in applications"
                        :key="application.id"
                    >

                        <td>{{ application.drive_name }}</td>
                        <td>{{ application.company }}</td>
                        <td>{{ application.application_date }}</td>
                        <td>

                            <span
                                class="badge bg-primary"
                            >
                                {{ application.status }}
                            </span>

                        </td>

                    </tr>

                </tbody>

            </table>

        </div>

    </div>

</div>

</template>

<script setup>

import Navbar from "../../components/Navbar.vue";

import { ref, onMounted } from "vue";
import api from "../../api/axios";
import { useRouter } from "vue-router";


const jobs = ref([]);
const applications = ref([]);
const router = useRouter();
const keyword = ref("");
const studentName = ref("");
const branch = ref("");
const cgpa = ref("");
const skills = ref("");

async function loadJobs(){

    const response = await api.get("/student/jobs");

    jobs.value = response.data;

}


async function loadDashboard() {

    const response = await api.get("/student/dashboard");

    studentName.value = response.data.student_name;

    branch.value = response.data.branch;

    cgpa.value = response.data.cgpa;

    skills.value = response.data.skills;

}


async function loadApplications(){

    const response = await api.get("/student/applications");

    applications.value = response.data;

}

async function applyJob(jobId){

    const response = await api.post("/student/apply/" + jobId);

    alert(response.data.message);

    loadApplications();

}


async function searchJobs(){

    const response = await api.get(
        "/student/jobs/search",
        {
            params:{
                keyword: keyword.value
            }
        }
    );

    jobs.value = response.data;

}


async function logout() {

    await api.post("/auth/logout");

    router.push("/login");

}


async function exportCSV() {

    await api.get("/student/export");

    setTimeout(() => {
        window.open("http://127.0.0.1:5000/student/export/download");
    }, 2000);

}


function editProfile() {

    router.push("/student/profile");

}

onMounted(()=>{

    loadDashboard();

    loadJobs();

    loadApplications();

});

</script>