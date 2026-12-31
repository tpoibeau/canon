---
layout: archive
title: "The project"
permalink: /project/
author_profile: true
---

Large collections of novels hold a great deal of knowledge about narrative forms, the evolution of genres and, more broadly, cultural history. CANON builds methods that keep the complexity of literary texts while working at the scale of whole literary archives.

## Approach

Natural language processing has largely ignored the body of knowledge developed by narratology, from Propp and Genette to Bakhtin, Eco, Baroni or Ryan. CANON brings these concepts into computational models, so that literary scholars can test long-debated hypotheses on thousands of books rather than on a handful of canonical works.

The method is user-centred: literary scholars formulate the research questions, choose among building-block models and, with NLP specialists, assemble more complex analyses suited to their own theories. Large language models are used for exploration, but always checked against manually annotated control corpora, and diagnostic tools will flag texts that a given model handles poorly.

## Corpora

- **French:** the [Chapitres corpus](https://doi.org/10.5281/zenodo.7446728) (1,928 novels, 1811–1994) and about 15,000 novels from Gallica, the digital library of the Bibliothèque nationale de France (1600–1950).
- **Russian:** a corpus of about 3,000 novels, built from openly available digital libraries.
- **English and other European languages:** English-language corpora, and corpora in other European languages for the comparative studies.

## Work packages

<span class="canon-wp wp1">WP1</span> **The evolution of the French novel**
- Corpus preparation, with the BnF DataLab
- Character space and character demography, voice, point of view, time and narrative structure
- The archive and the canon: novel complexity and the place of women writers

<span class="canon-wp wp2">WP2</span> **NLP for literary texts**
- New annotation tasks beyond character recognition: passage of time, plot structure
- Tools for long-text coreference, narrative voice, flashbacks
- An integrated model, visualisation and rigorous evaluation

<span class="canon-wp wp3">WP3</span> **French–Russian exchanges and women writers**
- Russian corpora and NLP tools, built with multilingual models
- Comparative studies: character demography, sentimental and moral themes from Genlis, Cottin or Sand
- Extension to other European literatures and to their mutual influences
- Guidelines for universal literary annotation

<span class="canon-wp wp4">WP4</span> **Re-assessing LLMs for literary studies**
- Generalisation versus memorisation
- LLMs as models of the human reader, compared with eye-tracking data
- LLMs as contextualised sources of interpretation

<span class="canon-wp wp5">WP5</span> **Dissemination**
- Teaching materials for schools and universities
- Enriched, full-cast audiobooks with artists
- Publications, two open-access monographs and an online technical guide

## Timeline

<table class="canon-gantt" aria-label="Project timeline over five years">
  <thead><tr><th></th><th>Year 1</th><th>Year 2</th><th>Year 3</th><th>Year 4</th><th>Year 5</th></tr></thead>
  <tbody>
    <tr><td class="label">WP1 · French novel</td><td colspan="5"><div class="track"><div class="bar wp1" style="left:0;width:70%"></div></div></td></tr>
    <tr><td class="label">WP2 · NLP for literature</td><td colspan="5"><div class="track"><div class="bar wp2" style="left:0;width:60%"></div></div></td></tr>
    <tr><td class="label">WP3 · French–Russian</td><td colspan="5"><div class="track"><div class="bar wp3" style="left:20%;width:80%"></div></div></td></tr>
    <tr><td class="label">WP4 · LLMs</td><td colspan="5"><div class="track"><div class="bar wp4" style="left:10%;width:60%"></div></div></td></tr>
    <tr><td class="label">WP5 · Dissemination</td><td colspan="5"><div class="track"><div class="bar wp5" style="left:0;width:100%"></div></div></td></tr>
  </tbody>
</table>

WP1 and WP2 run together during the first half of the project; work on Russian starts after the first year, building on what has been learned for French.

## Open science

Code will be modular and open source, so that a language model can be swapped for another without rewriting the pipeline. Corpora, annotation guidelines and evaluation data will be shared in standard formats, in the spirit of initiatives such as Universal Dependencies.
