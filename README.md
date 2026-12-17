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

The [notebook](https://github.com/decide-project-eu/LivestockHealthOntologyIntegration-CattlePigPoultryUsecase-/blob/main/PigPoultryCattleUsecase.ipynb) runs each SPARQL query on the demonstration data and saves the result as a CSV file in the folder `results/`. The values in the results are LHO terms, shown without the prefix LHO. The demonstration data are in the folder `data/`. The cattle, pig, poultry and flock files hold a few example records. The salmon file holds ten monthly reports of Scottish salmon farms (December 2024).

Tableau is used to create a visualisation tool for each species, called a barometer. The tool was first implemented for the cattle case and then replicated for the other species. The implementation for each species can be found in the DECIDE case studies: https://decide-project-eu.github.io/case-studies-website/.

### Poultry

SPARQL Query oultry sample-level diagnostic data, retrieves the poultry samples with their pathogen, breed, production stage, sample type, country, and result. SPARQL Query 5.2 retrieves all literal data properties and their values for one flock. The properties in the result describe the flock: its identifier, the veterinarian, the hatch date, the removal date, the growth curve, and whether birds were removed (thinned) during the production cycle.

**SPARQL Query  Poultry sample-level diagnostic data.**

![SPARQL Query 5.1](images/query_5_1.png)

Result on the demonstration data (`results/` holds the same table as a CSV file):

![Result of SPARQL Query Flock-level production data of one flock](images/result_5_1.png)

**SPARQL Query  Flock-level production data of one flock.**

![SPARQL Query 5.2](images/query_5_2.png)

Result on the demonstration data (`results/` holds the same table as a CSV file):

![Result of SPARQL Query 5.2](images/result_5_2.png)

**Poultry Barometer**

With the support of the poultry case group in DECIDE, the SPARQL query results are processed and then integrated into Tableau for visualization. The Poultry Barometer captures pathogen trends, enabling early warnings, informed vaccination decisions, and effective disease control on farms. The figure shows the barometer for infectious bronchitis virus strains. More details: https://decide-project-eu.github.io/case-studies-website/case-studies/poultry-barometer.html

![Poultry Barometer](images/poultry_barometer.png)

### Pigs

SPARQL Query 5.3 retrieves pig tissue samples that tested positive for a pathogen, taken during the finishing production stage. It filters results by sample type, production stage, and test result, returning related data like breed, country, province, and diagnostic test used. SPARQL Query 5.4 retrieves pig fluid samples that tested positive for a pathogen during the weaning production stage.

**SPARQL Query 5.3. Positive results in pig tissue samples during the finishing stage.**

![SPARQL Query 5.3](images/query_5_3.png)

Result on the demonstration data (`results/` holds the same table as a CSV file):

![Result of SPARQL Query 5.3](images/result_5_3.png)

**SPARQL Query 5.4. Positive results in pig fluid samples during the weaning stage.**

![SPARQL Query 5.4](images/query_5_4.png)

Result on the demonstration data (`results/` holds the same table as a CSV file):

![Result of SPARQL Query 5.4](images/result_5_4.png)

**Pig Barometer**

For the pig use case, the same visualisation approach is used as in the cattle case. With support from the pig group in DECIDE, the Pig Barometer was developed. It is an interactive dashboard that provides key insights into pathogen trends affecting pigs. More details: https://decide-project-eu.github.io/case-studies-website/case-studies/pig-barometer.html

![Pig Barometer](images/pig_barometer.png)

### Cattle, pigs and poultry in one query

SPARQL Query 5.5 retrieves samples and associated metadata from poultry, pig, and cattle health data with a focus on contagious diseases. The SELECT clause specifies the variables for retrieval and the WHERE clause defines a distinct pattern for each species. The UNION operator merges these patterns into a unified result. The results include samples from different labs, countries, and species. A dash means that the property is not recorded for this species.

**SPARQL Query 5.5. Samples and metadata across cattle, pigs, and poultry.**

![SPARQL Query 5.5](images/query_5_5.png)

Result on the demonstration data (`results/` holds the same table as a CSV file):

![Result of SPARQL Query 5.5](images/result_5_5.png)

**Cattle Barometer**

The European Veterinary Barometer for Bovine Respiratory Diseases, called the Cattle Barometer, shows the positive results for respiratory pathogens in cattle over time, by country, pathogen, breed, sample type and diagnostic test.

![Cattle Barometer](images/cattle_barometer.jpg)

### Salmon

SPARQL Query 5.6 retrieves metadata about salmon farming samples, including mortalities (kg), actual biomass (tonnes), water type, country, local authority, and date.

**SPARQL Query 5.6. Salmon records with mortality, biomass, water type, location, and date.**

![SPARQL Query 5.6](images/query_5_6.png)

Result on the demonstration data (`results/` holds the same table as a CSV file):

![Result of SPARQL Query 5.6](images/result_5_6.png)

**Salmon Barometer**

The Salmon Barometer calculates and displays monthly and yearly mortality rates, providing both temporal trends and geographic distribution through interactive maps. This tool enables stakeholders to monitor salmon health performance across regions and over time.

![Salmon Barometer](images/salmon_barometer.png)

Since it's under development and receiving new data, some errors and changes may be expected.


## Validation with SHACL

The RDF data written by the notebook (`output.rdf`) can be checked with SHACL shapes for the Livestock Health Ontology. The shapes state which properties a cattle, pig, poultry or salmon sample must have and which values are allowed.

```bash
pip install pyshacl
python shacl/validate_output.py
```

The folder `shacl/` holds the shapes (`lho-shapes.ttl`), the script, and the result for the demonstration data (`validation_summary.txt`, `validation_report.ttl`). The 26 demonstration records (3 cattle, 7 pig, 6 poultry, 10 salmon) pass with no violations and no warnings. The demonstration data and the ontology file follow LHO version 1.5.

The shapes are maintained, with example records for cattle, pigs, poultry and salmon, at https://github.com/sabanoor8867/SHACL-Validation.

Throughout the notebook, best practices for FAIR data management are emphasized, ensuring that the integrated data remains Findable, Accessible, Interoperable, and Reusable. Additionally, the use of ontologies and RDF enhances the Semantic richness of the data, enabling more advanced analysis and integration with other datasets in the future.

![Barometer colleborators](https://github.com/decide-project-eu/LivestockHealthOntologyIntegration-CattlePigPoultryUsecase-/assets/126476000/11ab0e61-37af-49ed-b492-b9eaab30a09d)





