# Assignment 2 – CI with Azure DevOps

## 1. Azure DevOps project and repository

Project: https://dev.azure.com/abdelhadilakaf/

Repository: MLOps

## 2. Azure CLI commands

```text
# Add the commands you used.
```
I creted the project and the repository using the interface and I got the git cordinationes 

Initiating Git and clone it to the remote and after that pushing the project
git remote add origin https://abdelhadilakaf@dev.azure.com/abdelhadilakaf/MLOps/_git/MLOps

So now I have the project on Repo in Azure DevOps

## 3. Pipeline implementation

The azure-pipelines.yml file defines an automated Continuous Integration (CI) pipeline in Azure DevOps.

- **Trigger:** Automatically starts the pipeline when code is pushed to the `main` branch.
- **Agent:** Uses `ubuntu-latest` as the build environment.
- **Python version:** Installs and configures Python 3.12.
- **Dependencies:** Upgrades pip and installs the packages listed in `requirements.txt`.
- **Testing:** Runs automated tests using `pytest` from the `tests/` directory.
- **Failure handling:** If any test fails, the pipeline stops and reports a failure.
- **Artifact publishing:** Publishes the application folder as an artifact named `hello-app`, which can be downloaded from Azure DevOps.


## 4. Successful pipeline run

![alt text](pipeline.png)

The pipeline ran successfully. It checked out the repository onto an ubuntu-latest agent, installed Python 3.12, and installed the project dependencies from requirements.txt. This confirms that the build environment is configured correctly. The run completed with every step passing, which meets the setup requirements of the assignment.

## 5. Tests

![alt text](image.png)

All of them (2)

## 6. Published artifact

![alt text](artifact.PNG)

What artifact was published?

## 7. Automatic CI trigger

Explain how a push to `main` triggered the pipeline.

## 8. Reflection

What is the main advantage of running these checks automatically after a push?
