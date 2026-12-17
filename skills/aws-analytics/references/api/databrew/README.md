# AWS Glue DataBrew API (databrew)

| Name | Description | Path |
|---|---|---|
| `BatchDeleteRecipeVersion` | Deletes one or more versions of a recipe at a time. | [operations-1.md](operations-1.md#batchdeleterecipeversion) |
| `CreateDataset` | Creates a new DataBrew dataset. | [operations-1.md](operations-1.md#createdataset) |
| `CreateProfileJob` | Creates a new job to analyze a dataset and create its data profile. | [operations-1.md](operations-1.md#createprofilejob) |
| `CreateProject` | Creates a new DataBrew project. | [operations-1.md](operations-1.md#createproject) |
| `CreateRecipe` | Creates a new DataBrew recipe. | [operations-1.md](operations-1.md#createrecipe) |
| `CreateRecipeJob` | Creates a new job to transform input data, using steps defined in an existing Glue DataBrew recipe | [operations-1.md](operations-1.md#createrecipejob) |
| `CreateRuleset` | Creates a new ruleset that can be used in a profile job to validate the data quality of a dataset. | [operations-1.md](operations-1.md#createruleset) |
| `CreateSchedule` | Creates a new schedule for one or more DataBrew jobs. | [operations-1.md](operations-1.md#createschedule) |
| `DeleteDataset` | Deletes a dataset from DataBrew. | [operations-1.md](operations-1.md#deletedataset) |
| `DeleteJob` | Deletes the specified DataBrew job. | [operations-1.md](operations-1.md#deletejob) |
| `DeleteProject` | Deletes an existing DataBrew project. | [operations-1.md](operations-1.md#deleteproject) |
| `DeleteRecipeVersion` | Deletes a single version of a DataBrew recipe. | [operations-1.md](operations-1.md#deleterecipeversion) |
| `DeleteRuleset` | Deletes a ruleset. | [operations-1.md](operations-1.md#deleteruleset) |
| `DeleteSchedule` | Deletes the specified DataBrew schedule. | [operations-1.md](operations-1.md#deleteschedule) |
| `DescribeDataset` | Returns the definition of a specific DataBrew dataset. | [operations-1.md](operations-1.md#describedataset) |
| `DescribeJob` | Returns the definition of a specific DataBrew job. | [operations-1.md](operations-1.md#describejob) |
| `DescribeJobRun` | Represents one run of a DataBrew job. | [operations-1.md](operations-1.md#describejobrun) |
| `DescribeProject` | Returns the definition of a specific DataBrew project. | [operations-1.md](operations-1.md#describeproject) |
| `DescribeRecipe` | Returns the definition of a specific DataBrew recipe corresponding to a particular version. | [operations-1.md](operations-1.md#describerecipe) |
| `DescribeRuleset` | Retrieves detailed information about the ruleset. | [operations-1.md](operations-1.md#describeruleset) |
| `DescribeSchedule` | Returns the definition of a specific DataBrew schedule. | [operations-1.md](operations-1.md#describeschedule) |
| `ListDatasets` | Lists all of the DataBrew datasets. | [operations-1.md](operations-1.md#listdatasets) |
| `ListJobRuns` | Lists all of the previous runs of a particular DataBrew job. | [operations-1.md](operations-1.md#listjobruns) |
| `ListJobs` | Lists all of the DataBrew jobs that are defined. | [operations-1.md](operations-1.md#listjobs) |
| `ListProjects` | Lists all of the DataBrew projects that are defined. | [operations-1.md](operations-1.md#listprojects) |
| `ListRecipeVersions` | Lists the versions of a particular DataBrew recipe, except for `LATEST_WORKING`. | [operations-1.md](operations-1.md#listrecipeversions) |
| `ListRecipes` | Lists all of the DataBrew recipes that are defined. | [operations-1.md](operations-1.md#listrecipes) |
| `ListRulesets` | List all rulesets available in the current account or rulesets associated with a specific resource (dataset). | [operations-1.md](operations-1.md#listrulesets) |
| `ListSchedules` | Lists the DataBrew schedules that are defined. | [operations-1.md](operations-1.md#listschedules) |
| `ListTagsForResource` | Lists all the tags for a DataBrew resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PublishRecipe` | Publishes a new version of a DataBrew recipe. | [operations-1.md](operations-1.md#publishrecipe) |
| `SendProjectSessionAction` | Performs a recipe step within an interactive DataBrew session that's currently open. | [operations-1.md](operations-1.md#sendprojectsessionaction) |
| `StartJobRun` | Runs a DataBrew job. | [operations-1.md](operations-1.md#startjobrun) |
| `StartProjectSession` | Creates an interactive session, enabling you to manipulate data in a DataBrew project. | [operations-1.md](operations-1.md#startprojectsession) |
| `StopJobRun` | Stops a particular run of a job. | [operations-1.md](operations-1.md#stopjobrun) |
| `TagResource` | Adds metadata tags to a DataBrew resource, such as a dataset, project, recipe, job, or schedule. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes metadata tags from a DataBrew resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateDataset` | Modifies the definition of an existing DataBrew dataset. | [operations-1.md](operations-1.md#updatedataset) |
| `UpdateProfileJob` | Modifies the definition of an existing profile job. | [operations-1.md](operations-1.md#updateprofilejob) |
| `UpdateProject` | Modifies the definition of an existing DataBrew project. | [operations-1.md](operations-1.md#updateproject) |
| `UpdateRecipe` | Modifies the definition of the `LATEST_WORKING` version of a DataBrew recipe. | [operations-1.md](operations-1.md#updaterecipe) |
| `UpdateRecipeJob` | Modifies the definition of an existing DataBrew recipe job. | [operations-1.md](operations-1.md#updaterecipejob) |
| `UpdateRuleset` | Updates specified ruleset. | [operations-1.md](operations-1.md#updateruleset) |
| `UpdateSchedule` | Modifies the definition of an existing DataBrew schedule. | [operations-1.md](operations-1.md#updateschedule) |
| Data types | Structures, unions, enums and errors referenced by the operations of `databrew`. | [shapes-1.md](shapes-1.md) |
