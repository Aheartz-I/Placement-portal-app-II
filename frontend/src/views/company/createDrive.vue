<template>

<Navbar />

<div class="container mt-4">

    <div class="card shadow">

        <div class="card-header">
            <h3>Create Placement Drive</h3>
        </div>

        <div class="card-body">


            <div class="mb-3">

                <label class="form-label">

                    Drive Name

                </label>

                <input

                    v-model="drive.drive_name"

                    class="form-control"

                >

            </div>


            <div class="mb-3">
                <label class="form-label">Job Title</label>
                <input
                    v-model="drive.title"
                    class="form-control"
                >
            </div>

            <div class="mb-3">
                <label class="form-label">Job Description</label>
                <textarea
                    v-model="drive.description"
                    class="form-control">
                </textarea>
            </div>

            <div class="mb-3">
                <label class="form-label">Eligibility Criteria</label>
                <textarea
                    v-model="drive.eligibility_criteria"
                    class="form-control">
                </textarea>
            </div>

            <div class="mb-3">
                <label class="form-label">Salary</label>
                <input
                    type="number"
                    v-model="drive.salary"
                    class="form-control"
                >
            </div>

            <div class="mb-3">
                <label class="form-label">Location</label>
                <input
                    v-model="drive.location"
                    class="form-control"
                >
            </div>

            <div class="mb-3">
                <label class="form-label">Skills Required</label>
                <input
                    v-model="drive.skills_required"
                    class="form-control"
                >
            </div>

            <div class="mb-3">
                <label class="form-label">Application Deadline</label>
                <input
                    type="date"
                    v-model="drive.application_deadline"
                    class="form-control"
                >
            </div>

            <button
                class="btn btn-success"
                @click="createDrive"
            >
                Create Placement Drive
            </button>

            <p class="text-success mt-3">
                {{ message }}
            </p>

        </div>

    </div>

</div>

</template>


<script setup>

import Navbar from "../../components/Navbar.vue";

import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../../api/axios";

const router = useRouter();

const message = ref("");

const drive = ref({

    drive_name:"",
    title:"",
    description:"",
    eligibility_criteria:"",
    salary:"",
    location:"",
    skills_required:"",
    application_deadline:""

});

async function createDrive(){

    console.log("Button clicked");

    try{

        const response = await api.post(
            "/company/jobs",
            drive.value
        );

        console.log("SUCCESS:", response);

        message.value = response.data.message;

        setTimeout(() => {
            router.push("/company/dashboard");
        }, 1000);

    }
    catch(error){

        console.log("ERROR:", error);

        if(error.response){
            console.log(error.response.data);
            message.value = error.response.data.message;
        }
        else{
            message.value = "Server Error";
        }

    }

}

</script>