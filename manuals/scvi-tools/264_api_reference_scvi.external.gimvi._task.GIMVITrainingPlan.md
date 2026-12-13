# scvi.external.gimvi._task.GIMVITrainingPlan

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.gimvi._task.GIMVITrainingPlan.html

# scvi.external.gimvi.\_task.GIMVITrainingPlan

class scvi.external.gimvi.\_task.GIMVITrainingPlan(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_task.py#L19-L153)
Bases: [`AdversarialTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.AdversarialTrainingPlan.html#scvi.train.AdversarialTrainingPlan "scvi.train._trainingplans.AdversarialTrainingPlan")

gimVI training plan.

## Attributes table

|                                                                                                                            |     |
|----------------------------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.gimvi._task.GIMVITrainingPlan.training "scvi.external.gimvi._task.GIMVITrainingPlan.training") |     |

## Methods table

|                                                                                                                                                                                   |                                        |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| [`on_validation_epoch_end`](#scvi.external.gimvi._task.GIMVITrainingPlan.on_validation_epoch_end "scvi.external.gimvi._task.GIMVITrainingPlan.on_validation_epoch_end")()         | Aggregate validation step information. |
| [`training_step`](#scvi.external.gimvi._task.GIMVITrainingPlan.training_step "scvi.external.gimvi._task.GIMVITrainingPlan.training_step")(batch, batch_idx)                       | Training step.                         |
| [`validation_step`](#scvi.external.gimvi._task.GIMVITrainingPlan.validation_step "scvi.external.gimvi._task.GIMVITrainingPlan.validation_step")(batch, batch_idx, dataloader_idx) | Validation step.                       |

## Attributes

GIMVITrainingPlan.training

## Methods

GIMVITrainingPlan.on_validation_epoch_end()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_task.py#L138-L153)
Aggregate validation step information.

<!-- -->

GIMVITrainingPlan.training_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_task.py#L38-L115)
Training step.

<!-- -->

GIMVITrainingPlan.validation_step(*batch*, *batch_idx*, *dataloader_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_task.py#L117-L136)
Validation step.
