# LivestockHealthOntologyIntegration-CattlePigPoultryUsecase-

[![DOI](https://zenodo.org/badge/793473371.svg)](https://zenodo.org/doi/10.5281/zenodo.13354889)

For demonstration purposes, a Python notebook with a small dataset of labs has been uploaded here. It provides a detailed guide to integrating and analyzing poultry, pig, and cattle health data while adhering to FAIR principles.


The notebook titled ["PigPoultryCattleUsecase.ipynb"](https://github.com/decide-project-eu/LivestockHealthOntologyIntegration-CattlePigPoultryUsecase-/blob/main/PigPoultryCattleUsecase.ipynb) is a comprehensive guide to integrating and analyzing livestock health data for poultry, pig, and cattle, while adhering to FAIR principles and utilizing ontologies and RDF (Resource Description Framework).

It begans with step by step approach is shown below as shown below:
![Figure 1: Ontology-Driven Knowledge-based Farm Animal Data Management (ODKFADM)](images/odkfadm_framework.png)


In step 1 it acquiring data, covering various sources such as laboratory records, veterinary reports, and sensor data. The data acquisition process ensures that the data is Findable and Accessible by providing clear documentation on its sources and formats.

Next, the notebook focuses on transforming the acquired data into RDF format, which enables interoperability and enhances data Reusability. This process involves mapping the data to a predefined ontology (available in the "ontology" folder), ensuring that it is Interoperable across different datasets and systems.

# The general view of ontology is shown below.

![image](https://github.com/decide-project-eu/LivestockHealthOntologyIntegration-CattlePigPoultryUsecase-/assets/126476000/a172c45e-449f-4f3e-83c5-a90414b8db4c)



Once the data is converted into RDF, the notebook constructs a knowledge graph, representing the relationships between different entities such as samples, diseases, pathogen, and locations. This knowledge graph facilitates advanced querying and analysis, allowing users to extract valuable insights from the integrated data.

## Queries, results and barometers for each species

The [notebook](https://github.com/decide-project-eu/LivestockHealthOntologyIntegration-CattlePigPoultryUsecase-/blob/main/PigPoultryCattleUsecase.ipynb) runs each SPARQL query on the demonstration data and saves the result as a CSV file in the folder `results/`. The values in the results are LHO terms, shown without the prefix LHO. The demonstration data are in the folder `data/`. The cattle, pig and poultry files hold a few example records. The flock data are individuals of the ontology itself. The salmon file holds ten monthly reports of Scottish salmon farms (December 2024).

Tableau is used to create a visualisation tool for each species, called a barometer. The tool was first implemented for the cattle case and then replicated for the other species. The implementation for each species can be found in the DECIDE case studies: https://decide-project-eu.github.io/case-studies-website/.

### Poultry

The first query retrieves the poultry samples with their pathogen, breed, production stage, sample type, country, and result. The second query retrieves all literal data properties and their values for one flock, here the flock `FlockID_261895` of the ontology. The properties in the result describe the flock: its identifier, the veterinarian, the hatch date, the removal date, the growth curve, and whether birds were removed (thinned) during the production cycle.

**Query: Poultry sample-level diagnostic data**

![Query: Poultry sample-level diagnostic data](images/query_poultry_samples.png)

Result on the demonstration data (`results/poultry_samples.csv`):

![Result: Poultry sample-level diagnostic data](images/result_poultry_samples.png)

**Query: Flock-level production data of one flock**

![Query: Flock-level production data of one flock](images/query_poultry_flock.png)

Result on the demonstration data (`results/poultry_flock.csv`):

![Result: Flock-level production data of one flock](images/result_poultry_flock.png)

**Poultry Barometer**

With the support of the poultry case group in DECIDE, the SPARQL query results are processed and then integrated into Tableau for visualization. The Poultry Barometer captures pathogen trends, enabling early warnings, informed vaccination decisions, and effective disease control on farms. The figure shows the barometer for infectious bronchitis virus strains. More details: https://decide-project-eu.github.io/case-studies-website/case-studies/poultry-barometer.html

![Poultry Barometer](images/poultry_barometer.png)

### Pigs

The first query retrieves pig tissue samples that tested positive for a pathogen, taken during the finishing production stage. It filters results by sample type, production stage, and test result, returning related data like breed, country, province, and diagnostic test used. The second query retrieves pig fluid samples that tested positive for a pathogen during the weaning production stage.

**Query: Positive results in pig tissue samples during the finishing stage**

![Query: Positive results in pig tissue samples during the finishing stage](images/query_pig_tissue_finishing.png)

Result on the demonstration data (`results/pig_tissue_finishing.csv`):

![Result: Positive results in pig tissue samples during the finishing stage](images/result_pig_tissue_finishing.png)

**Query: Positive results in pig fluid samples during the weaning stage**

![Query: Positive results in pig fluid samples during the weaning stage](images/query_pig_fluid_weaning.png)

Result on the demonstration data (`results/pig_fluid_weaning.csv`):

![Result: Positive results in pig fluid samples during the weaning stage](images/result_pig_fluid_weaning.png)

**Pig Barometer**

For the pig use case, the same visualisation approach is used as in the cattle case. With support from the pig group in DECIDE, the Pig Barometer was developed. It is an interactive dashboard that provides key insights into pathogen trends affecting pigs. More details: https://decide-project-eu.github.io/case-studies-website/case-studies/pig-barometer.html

![Pig Barometer](images/pig_barometer.png)

### Cattle, pigs and poultry in one query

This query retrieves samples and associated metadata from poultry, pig, and cattle health data with a focus on contagious diseases. The SELECT clause specifies the variables for retrieval and the WHERE clause defines a distinct pattern for each species. The UNION operator merges these patterns into a unified result. The results include samples from different labs, countries, and species. A dash means that the property is not recorded for this species.

**Query: Samples and metadata across cattle, pigs, and poultry**

![Query: Samples and metadata across cattle, pigs, and poultry](images/query_cross_species.png)

Result on the demonstration data (`results/cross_species.csv`):

![Result: Samples and metadata across cattle, pigs, and poultry](images/result_cross_species.png)

**Cattle Barometer**

The European Veterinary Barometer for Bovine Respiratory Diseases, called the Cattle Barometer, shows the positive results for respiratory pathogens in cattle over time, by country, pathogen, breed, sample type and diagnostic test.

![Cattle Barometer](images/cattle_barometer.jpg)

### Salmon

This query retrieves metadata about salmon farming samples, including mortalities (kg), actual biomass (tonnes), water type, country, local authority, and date.

**Query: Salmon records with mortality, biomass, water type, location, and date**

![Query: Salmon records with mortality, biomass, water type, location, and date](images/query_salmon.png)

Result on the demonstration data (`results/salmon.csv`):

![Result: Salmon records with mortality, biomass, water type, location, and date](images/result_salmon.png)

**Salmon Barometer**

The Salmon Barometer calculates and displays monthly and yearly mortality rates, providing both temporal trends and geographic distribution through interactive maps. This tool enables stakeholders to monitor salmon health performance across regions and over time.

![Salmon Barometer](images/salmon_barometer.png)

Since it's under development and receiving new data, some errors and changes may be expected.


## Validation with SHACL

Mapping to the ontology gives the data a common meaning, but it does not guarantee that every record is complete or written in the same format. The Shapes Constraint Language (SHACL), a standard of the World Wide Web Consortium, describes the conditions that RDF data must meet. SHACL shapes were written for the four sample classes of the LHO (version 1.5): one node shape per class, with property shapes that state which properties a sample must have, how many values each property may have, and which values are allowed. Two further shapes apply to all species.

| Shape | Target class | What is checked | Severity |
|---|---|---|---|
| CattleSampleShape | CattleSample | One of the seven BRD pathogens; one result (0 or 1); one diagnostic test (PCR, Culture, or NPS); one sample type (BAL, Swab, Autopsy, TTA, Missing, or Unknown); one date written as YYYY-MM-DD or DD/MM/YYYY; one country | Violation |
| PigSampleShape | PigSample | One of the four pig pathogens; one result (0 or 1); one diagnostic test; at most one production stage; one date written as YYYY-MM-DD; one country. The sample type is one of Tissue, Fluid, Swab, Feces, or Blood | Violation; warning for the sample type |
| PoultrySampleShape | PoultrySample | One IB genotype of the Poultry Barometer list, or "other"; one result (0 or 1); one production stage; one sample type; one date written as YYYY-MM-DD or as a quarter (YYYY-Qn); one country | Violation |
| SalmonSampleShape | SalmonSample | One mortality value; one actual biomass value; water type Seawater or Freshwater; at most one local authority; one date written as YYYY-MM-DD; one country | Violation |
| PlaceholderValueShape | CattleSample, PigSample, PoultrySample | Province, breed, and production stage are not "nan"; "Missing" and "Unknown" are accepted, because they are categories of the barometer data | Warning |
| DeclaredPropertyShape | All four sample classes | Every LHO property used in the data is declared in the ontology (constraint written in SPARQL) | Warning |

Each result of the validation has one of two severity levels. A violation means that the record cannot be used as it is, for example because the test result is missing or the date cannot be read. A warning means that the record can be used but a value needs attention, for example a province written as "nan", which is left over from the conversion.

### Result for the demonstration data of this repository

The RDF data written by the notebook (`output.rdf`) can be checked with:

```bash
pip install pyshacl
python shacl/validate_output.py
```

The folder `shacl/` holds the shapes (`lho-shapes.ttl`), the script, and the result (`validation_summary.txt`, `validation_report.ttl`).

| Records | Checked | Violations | Warnings |
|---|---|---|---|
| Cattle samples | 3 | 0 | 0 |
| Pig samples | 7 | 0 | 0 |
| Poultry samples | 6 | 0 | 0 |
| Salmon reports | 10 | 0 | 0 |
| Total | 26 | 0 | 0 |

The demonstration data and the ontology file follow LHO version 1.5.

### Result for example records with planted problems

The shapes were also run with pySHACL on synthetic example records that have the same structure as the DECIDE data: one file with one complete record for each use case, and one file per use case in which problems were planted on purpose. The real laboratory data are not part of this validation. The shapes, the example records, and the validation reports are at https://github.com/sabanoor8867/SHACL-Validation.

| File | Samples | Problems planted | Violations | Warnings |
|---|---|---|---|---|
| ideal_example.ttl | 4 | None (one complete record per use case) | 0 | 0 |
| cattle_example.ttl | 5 | Missing result, pathogen outside the BRD list, two results, province "nan" | 3 | 1 |
| pig_example.ttl | 4 | Missing result, sample type outside the LHO classes, two production stages | 2 | 1 |
| poultry_example.ttl | 4 | Genotype "4/91" converted to "491", missing production stage, unreadable date | 3 | 0 |
| salmon_example.ttl | 4 | Missing mortality, water type "sea", two local authorities, missing date | 4 | 0 |

The file with the complete records passed with no violations and no warnings, and every planted problem was found in the other four files: 12 violations and 2 warnings in 17 records. For example, a cattle sample without a test result received a violation, because a missing result cannot be counted as negative. For each problem, the validation report names the sample, the property, the value, and the reason. The shapes therefore detect the kinds of problems that occur when laboratory exports are converted to RDF, and that a SPARQL query would pass over without a message.

Throughout the notebook, best practices for FAIR data management are emphasized, ensuring that the integrated data remains Findable, Accessible, Interoperable, and Reusable. Additionally, the use of ontologies and RDF enhances the Semantic richness of the data, enabling more advanced analysis and integration with other datasets in the future.

![Barometer colleborators](https://github.com/decide-project-eu/LivestockHealthOntologyIntegration-CattlePigPoultryUsecase-/assets/126476000/11ab0e61-37af-49ed-b492-b9eaab30a09d)





