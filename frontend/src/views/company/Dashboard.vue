<template>

<Navbar />

<div class="container mt-4">

    <div class="d-flex justify-content-between align-items-center mb-4">    

        <div>

            <h1 class="fw-bold">
                Welcome, {{ companyName }}
            </h1>

            <br>

            <p class="text-muted mb-1">
                Company Dashboard
            </p>

            <small class="text-secondary">

                <b>Industry:</b> {{ industry }}

                <br>

                <b>Location:</b> {{ location }}

                <br>

                <b>Website:</b> {{ website }}

                <br>

                <b>HR Contact:</b> {{ hrContact }}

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
    class="btn btn-secondary me-2"
    @click="editProfile">

    Edit Profile

    </button>

    <br><br>

    <div class="row mb-4">

        <div class="col-md-6">

            <div class="card">

                <div class="card-body">

                    <h5>Total Jobs</h5>

                    <h2>{{ totalJobs }}</h2>

                </div>

            </div>

        </div>

        <div class="col-md-6">

            <div class="card">

                <div class="card-body">

                    <h5>Total Applications</h5>

                    <h2>{{ totalApplications }}</h2>

                </div>

            </div>

        </div>

    </div>

    <div class="mb-3">


        <button
            class="btn btn-primary me-2"
            @click="generateReport"
        >
            Generate Report
        </button>

        <button
            class="btn btn-warning"
            @click="sendReminders"
        >
            Run Reminder Now
        </button>

        <router-link
            to="/company/create-drive"
            class="btn btn-primary ms-2"
        >
            Create Placement Drive
        </router-link>

    </div>

    <div class="card">

        <div class="card-header">

            Placement Drives

        </div>

        <div class="card-body">

            <table class="table table-bordered">

                <thead>

                    <tr>

                        <th>Drive Name</th>
                        <th>Job Title</th>
                        <th>Status</th>
                        <th>Approval</th>
                        <th>Applications</th>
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

                        <td>{{ job.status }}</td>

                        <td>

                            <span
                                v-if="job.approval_status"
                                class="badge bg-success"
                            >
                                Approved
                            </span>

                            <span
                                v-else
                                class="badge bg-warning text-dark"
                            >
                                Pending
                            </span>

                        </td>

                        <td>

                            {{ job.application_count || 0 }}

                        </td>

                        <td>

                            <button
                                v-if="job.status == 'Active'"
                                class="btn btn-warning btn-sm me-2"
                                @click="closeJob(job.id)"
                            >
                                Close
                            </button>

                            <button
                                v-else
                                class="btn btn-success btn-sm me-2"
                                @click="openJob(job.id)"
                            >
                                Open
                            </button>

                            <button
                                class="btn btn-primary btn-sm"
                                @click="viewApplications(job.id)"
                            >
                                View Applications
                            </button>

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
import { useRouter } from "vue-router";
import api from "../../api/axios";

const companyName = ref("");
const industry = ref("");
const location = ref("");
const website = ref("");
const hrContact = ref("");
const totalJobs = ref(0);
const totalApplications = ref(0);
const jobs = ref([]);
const router = useRouter();

async function loadDashboard() {

    const response = await api.get("/company/dashboard");

    companyName.value = response.data.company_name;

    industry.value = response.data.industry;

    location.value = response.data.location;

    website.value = response.data.website;

    hrContact.value = response.data.hr_contact;

    totalJobs.value = response.data.total_jobs;

    totalApplications.value = response.data.total_applications;

}

async function loadJobs(){

    const response = await api.get("/company/jobs");

    jobs.value = response.data;

}


async function generateReport(){

    await api.get("/company/report");

    setTimeout(() => {
        window.open("http://127.0.0.1:5000/company/report/download");
    }, 2000);

}

async function sendReminders(){

    const response = await api.post("/company/send-reminders");

    alert(response.data.message);

}


async function logout() {

    await api.post("/auth/logout");

    router.push("/login");

}



function viewApplications(jobId){

    router.push("/company/applications/" + jobId);

}

async function closeJob(id){

    await api.put("/company/jobs/close/" + id);

    loadJobs();

}


async function openJob(id){

    await api.put("/company/jobs/open/" + id);

    loadJobs();

}


function editProfile(){

    router.push("/company/profile");

}

onMounted(()=>{

    loadDashboard();

    loadJobs();

});

</script>