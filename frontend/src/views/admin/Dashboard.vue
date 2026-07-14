<template>

<Navbar />

<div class="container mt-4">

    <div class="d-flex justify-content-between align-items-center mb-4">

        <h2>Welcome Admin</h2>

        <button
            class="btn btn-danger"
            @click="logout"
        >
            Logout
        </button>

    </div>

    <div class="row mb-4">

        <div class="col-md-3">
            <div class="card">
                <div class="card-body text-center">
                    <h6>Total Students</h6>
                    <h2>{{ totalStudents }}</h2>
                </div>
            </div>
        </div>

        <div class="col-md-3">
            <div class="card">
                <div class="card-body text-center">
                    <h6>Total Companies</h6>
                    <h2>{{ totalCompanies }}</h2>
                </div>
            </div>
        </div>

        <div class="col-md-3">
            <div class="card">
                <div class="card-body text-center">
                    <h6>Total Placement Drives</h6>
                    <h2>{{ totalJobs }}</h2>
                </div>
            </div>
        </div>

        <div class="col-md-3">
            <div class="card">
                <div class="card-body text-center">
                    <h6>Total Applications</h6>
                    <h2>{{ totalApplications }}</h2>
                </div>
            </div>
        </div>

    </div>

    
    <div class="card mb-4">

        <div class="card-header">

            Registered Companies

        </div>


        <div class="mb-3">

            <input
                class="form-control"
                placeholder="Search company..."
                v-model="companyKeyword"
                @input="searchCompanies"
            >

        </div>


        <div class="card-body">

            <table class="table table-bordered">

                <thead>

                    <tr>

                        <th>ID</th>
                        <th>Company</th>
                        <th>Email</th>
                        <th>Approval</th>
                        <th>Account</th>
                        <th>Actions</th>

                    </tr>

                </thead>

                <tbody>

                    <tr v-for="company in companies" :key="company.id">

                        <td>{{ company.id }}</td>

                        <td>{{ company.company_name }}</td>

                        <td>{{ company.email }}</td>

                        <td>

                            <span
                                v-if="company.approval_status"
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

                            <span
                                v-if="company.is_blacklisted"
                                class="badge bg-danger"
                            >
                                Blacklisted
                            </span>

                            <span
                                v-else
                                class="badge bg-primary"
                            >
                                Active
                            </span>

                        </td>

                        <td>

                            

                            <button
                                v-if="!company.approval_status"
                                class="btn btn-success btn-sm me-2"
                                @click="approveCompany(company.id)"
                            >
                                Approve
                            </button>

                            

                            <button
                                v-if="company.approval_status"
                                class="btn btn-warning btn-sm me-2"
                                @click="rejectCompany(company.id)"
                            >
                                Reject
                            </button>

                            

                            <button
                                v-if="!company.is_blacklisted"
                                class="btn btn-danger btn-sm"
                                @click="blacklistCompany(company.id)"
                            >
                                Blacklist
                            </button>

                            

                            <button
                                v-else
                                class="btn btn-secondary btn-sm"
                                @click="unblacklistCompany(company.id)"
                            >
                                Unblacklist
                            </button>

                        </td>

                    </tr>

                </tbody>

            </table>

        </div>

    </div>

    

    <div class="card mb-4">

        <div class="card-header">

            Registered Students

        </div>


        <div class="mb-3">

        <input
            class="form-control"
            placeholder="Search student..."
            v-model="studentKeyword"
            @input="searchStudents"
        >

        </div>


        <div class="card-body">

            <table class="table table-bordered">

                <thead>

                    <tr>

                        <th>ID</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Status</th>
                        <th>Action</th>

                    </tr>

                </thead>

                <tbody>

                    <tr v-for="student in students" :key="student.id">

                        <td>{{ student.id }}</td>

                        <td>{{ student.full_name }}</td>

                        <td>{{ student.email }}</td>

                        <td>

                            <span
                                v-if="student.is_active"
                                class="badge bg-primary"
                            >
                                Active
                            </span>

                            <span
                                v-else
                                class="badge bg-danger"
                            >
                                Inactive
                            </span>

                        </td>

                        <td>

                            <button
                                v-if="student.is_active"
                                class="btn btn-warning btn-sm me-2"
                                @click="deactivateStudent(student.id)"
                            >
                                Deactivate
                            </button>

                            <button
                                v-else
                                class="btn btn-success btn-sm"
                                @click="activateStudent(student.id)"
                            >
                                Activate
                            </button>

                        </td>

                    </tr>

                </tbody>

            </table>

        </div>

    </div>



    <div class="card mb-4">

        <div class="card-header">
            Placement Drives
        </div>

        <div class="card-body">

            <table class="table table-bordered">

                <thead>

                    <tr>

                        <th>Drive Name</th>
                        <th>Job Title</th>
                        <th>Company</th>
                        <th>Status</th>
                        <th>Approval</th>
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

                        <td>
                            {{ job.status }}
                        </td>

                        <td>

                        <span
                        v-if="job.approval_status"
                        class="badge bg-success">

                        Approved

                        </span>

                        <span
                        v-else
                        class="badge bg-warning text-dark">

                        Pending

                        </span>

                        </td>

                        <td>

                        <button
                        v-if="!job.approval_status"
                        class="btn btn-success btn-sm"
                        @click="approveDrive(job.id)">

                        Approve

                        </button>

                        <button
                        v-else
                        class="btn btn-danger btn-sm"
                        @click="rejectDrive(job.id)">

                        Reject

                        </button>

                        </td>

                    </tr>

                </tbody>

            </table>

        </div>

    </div>



    <div class="card">

        <div class="card-header">
            Job Applications
        </div>

        <div class="card-body">

            <table class="table table-bordered">

                <thead>

                    <tr>

                        <th>Student</th>
                        <th>Placement Drive</th>
                        <th>Company</th>
                        <th>Status</th>
                        <th>Applied On</th>

                    </tr>

                </thead>

                <tbody>

                    <tr
                        v-for="application in applications"
                        :key="application.id"
                    >

                        <td>{{ application.student_name }}</td>

                        <td>{{ application.drive_name }}</td>

                        <td>{{ application.company_name }}</td>

                        <td>{{ application.status }}</td>

                        <td>
                            {{
                                new Date(application.application_date).toLocaleString(
                                "en-IN",
                                {
                                    timeZone: "Asia/Kolkata",
                                    dateStyle: "medium",
                                    timeStyle: "short"
                                }
                                )
                            }}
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


const totalStudents = ref(0)

const totalCompanies = ref(0)

const totalJobs = ref(0)

const totalApplications = ref(0)


const companies = ref([]);
const students = ref([]);
const jobs = ref([]);
const applications = ref([])

const companyKeyword = ref("");
const studentKeyword = ref("");

const router = useRouter();


async function loadDashboard(){

    const response = await api.get("/admin/dashboard");

    totalStudents.value = response.data.total_students;

    totalCompanies.value = response.data.total_companies;

    totalJobs.value = response.data.total_jobs;

    totalApplications.value = response.data.total_applications;

}


async function loadCompanies() {

    const response = await api.get("/admin/companies");

    companies.value = response.data;

}


async function loadStudents() {

    const response = await api.get("/admin/students");

    students.value = response.data;

}


async function loadJobs() {

    const response = await api.get("/admin/jobs");

    jobs.value = response.data;

}

async function loadApplications() {

    const response = await api.get("/admin/applications");

    applications.value = response.data;

}


async function searchCompanies() {

    const response = await api.get(
        "/admin/companies/search",
        {
            params: {
                keyword: companyKeyword.value
            }
        }
    );

    companies.value = response.data;

}


async function searchStudents() {

    const response = await api.get(
        "/admin/students/search",
        {
            params: {
                keyword: studentKeyword.value
            }
        }
    );

    students.value = response.data;

}



async function activateStudent(id) {

    await api.put("/admin/students/activate/" + id);

    loadStudents();

}

async function deactivateStudent(id) {

    await api.put("/admin/students/deactivate/" + id);

    loadStudents();

}



async function approveCompany(id) {

    await api.put("/admin/companies/approve/" + id);

    loadCompanies();

}


async function rejectCompany(id) {

    await api.put("/admin/companies/reject/" + id);

    loadCompanies();

}


async function blacklistCompany(id) {

    await api.put("/admin/companies/blacklist/" + id);

    loadCompanies();

}


async function unblacklistCompany(id) {

    await api.put("/admin/companies/unblacklist/" + id);

    loadCompanies();

}



async function approveDrive(id){

    await api.put("/admin/jobs/approve/" + id)

    loadJobs()

}

async function rejectDrive(id){

    await api.put("/admin/jobs/reject/" + id)

    loadJobs()

}


async function logout() {

    await api.post("/auth/logout");

    router.push("/login");

}

onMounted(() => {

    loadDashboard();

    loadCompanies();

    loadStudents();

    loadJobs();

    loadApplications();

});

</script>