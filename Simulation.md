
This simulation completely generates [genotypes](#genotype-simulation) (G) and [phenotypes](#phenotypes) (Y) for multiple simulated [ancestries](#ancestries) while controlling for the heritability ($h^2$) within and across said ancestries. The genotypes are generated from a set of simulated allelic frequencies ($f$). We simulate ancestries by creating clusters of allelic frequencies


```mermaid
flowchart TB
  
  geneInput --> common
  input --> SNPeffects
  subpopulations --> subjGeno
  subjGeno --> geneEffects 
  ethBalance --> subjAncestry
  siteInput --> balance
  causalShared -->geneEffects

  balance --> subjSite

  subgraph User Input
    balance(Ancestry cross \n site balance)
    geneInput("# SNPs \n # Ancestries \n p(Causal) \n p(Shared)")
    siteInput("# subjects \n # sites \n balance")
    input("Heritability")
  end

  subgraph Allele frequencies 
    causalShared(Simulate Causal and shared regions) --> common
    common(Simulate \n Common ancestry) --> subpopulations(Simulate \n modern ancestries)
  end

  subgraph Study design
    balance(Simulate numbers \n at each site) -->  ethBalance(Simulate ancestries \n at each site)
  end

  subgraph Subjects
     subjSite(Sample subject \n Site)
     subjAncestry(Sample subject \n Ancestry)
     subjGeno(Sample subject \n genotype)

    subjSite --> subjAncestry --> subjGeno
  end

  subgraph Effects
    SNPeffects(Simulate SNP effects)
    geneEffects(Compute gene \n effects)

    SiteEffects(Simulate Site effects)
    errors(Simulate \n noise)

    phenotype(Simulate phenotype)
    
    
    SNPeffects --> geneEffects
    geneEffects --> phenotype
    SiteEffects --> phenotype
    errors --> phenotype 
  end
``````



# Genotype simulation

The simulation starts by simulating Single Nucleotide Polymorphisms at $M$ positions sequencing in multiple subjects ($N$) across potentially multiple ancestries ($O$). The genotypes are simulated in multiple steps: 

1. [Simulating allelic frequency of a "common ancester"](#commmon-ancester)
2. [Simulating allelic frequencies of a set of ancestries that are descendent from the "common ancester"](#ancestries)
3. [Simulate subject genotypes based on their assigned ancestry](#)

Each of these steps are outlined in further detail below

## Commmon Ancester

Each subject ($i\in \{1\dots N\}$) in this simulation is assumed to come from exactly one of multiple ancestries (there is no admixing). Each ancestry is assumed to spring from a common ancestor (as is supported through modern evolutionary theory). 

```mermaid
flowchart TB
  common(Common Ancestry)
  a1(Ancestry 1)
  a2(Ancestry 2)
  more(...)

  common --> a1
  common -->a2
  common --> more

```
![Diagram of ancestral relatedness structure](figures/relatednessTree.png)

The common ancester is defined by a vector of allelic frequencies ($f_{*0}$) across all SNPs ($j\in \{1\dots M\}$). The common allele frequencies are simulated form a uniform distribution with lower and upper parameters 0.05 and 0.95 to avoid allele frequencies that would be filtered out for analysis anyway (minor allele frequencies < 0.05). The sampling distribution is desribed as

```math
f_{j0} \stackrel{iid}{\sim} Uniform(0.05,0.95)
```


## Ancestries
Furthermore, for simulation purposes, we assume that the resulting modern ancestries derived from said common ancestor are derived from stochastic differences in allelic frequencies. More precisely, we assume that each ancestry is a random realization of a Beta distribution with the same mean as the common ancestry and an appropriately chosen variance. This amounts to a sampling as follows

```math
f_{jk} \stackrel{indep}{\sim} Beta()
```

The full vector is sampled as

```math
f_{*k} \sim Beta()
```

## Genotypes

The genotypes of each of the subjects are assumed to be independent draws from a $binomial(2, f_{*k})$ given the subjects ancestry k

```math
G_{ij} \sim Bin(2, f_{jk})
```


# Phenotypes

The phenotypes are simulated such that 

1. The heritability is controlled to a prespecified value ($h^2$)
2. The affect of a given SNP is related to it's allelic frequency

It has been suggested that a SNP effect is related to its observed frequency. ADD A CITATION AND AN IMAGE FOR THAT.



# Appendix of symbols

| Symbol | Definition |
| ------ | ---------- |
| $N$ | Number of subjects |
| $M$ | Number of SNPs |
| $O$ | Number of ancestries |
| $i$ | Subject index, $i \in \{1, \dots , N\}$ |
| $j$ | SNP index, $j\in \{1, \dots, M\}$|
| $k$ | Subject ancestry, $k\in \{0\dots O\}$ |
| $f$ | allelic frequencies, dimension $M \times O$ |
| $f_{*k}$ | column vector of allelic frequencies for ancestry $k$ |
| $\tau$ | variance associated with simulating allelic frequencies of the ancestries derived from the common ancestor |







