<template>

<Navbar />

<div class="container mt-4">

    <h2>Applications</h2>

    <table class="table table-bordered">

        <thead>

            <tr>

                <th>Student</th>
                <th>Branch</th>
                <th>CGPA</th>
                <th>Skills</th>
                <th>Resume</th>
                <th>Status</th>
                <th>Action</th>

            </tr>

        </thead>

        <tbody>

            <tr
                v-for="application in applications"
                :key="application.application_id"
            >

                <td>{{ application.student_name }}</td>

                <td>{{ application.branch }}</td>

                <td>{{ application.cgpa }}</td>

                <td>{{ application.skills }}</td>

                <td>

                    <button
                        class="btn btn-primary btn-sm"
                        @click="downloadResume(application.student_id)"
                    >
                        Download
                    </button>

                </td>

                <td>{{ application.status }}</td>

                <td>

                    <select
                        class="form-select"
                        v-model="application.status"
                        @change="updateStatus(application)"
                    >

                        <option>Applied</option>
                        <option>Shortlisted</option>
                        <option>Interview</option>
                        <option>Offer</option>
                        <option>Rejected</option>
                        <option>Placed</option>

                    </select>

                </td>

            </tr>

        </tbody>

    </table>

</div>

</template>

<script setup>

import Navbar from "../../components/Navbar.vue";

import { ref, onMounted } from "vue";
import { useRoute } from "vue-router";
import api from "../../api/axios";

const applications = ref([]);

const route = useRoute();

async function loadApplications(){

    const response = await api.get(
        "/company/jobs/" + route.params.jobId + "/applications"
    );

    applications.value = response.data;

}

async function updateStatus(application){

    await api.put(

        "/company/applications/" +
        application.application_id +
        "/status",

        {

            status: application.status

        }

    );

}


async function downloadResume(studentId) {

    try {

        const response = await api.get(
            "/company/resume/" + studentId,
            {
                responseType: "blob"
            }
        );

        const url = window.URL.createObjectURL(response.data);

        const link = document.createElement("a");

        link.href = url;

        link.download = "Resume.pdf";

        link.click();

    }

    catch {

        alert("Resume not uploaded.");

    }

}


onMounted(loadApplications);

</script>