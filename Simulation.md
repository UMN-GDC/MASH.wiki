---
execute:
  echo: false
---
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
  geneInput --> causalShared

  subgraph User Input
    geneInput("# SNPs, (M) \n # Ancestries (O) \n Proportion causal (p) \n Proportion similar, p(Shared)")
    siteInput("# subjects (N) \n # sites (N_S) \n balance")
    input("Heritability, h2")
  end

  subgraph Allele frequencies 
    causalShared(Simulate Causal and shared regions) --> common
    common(Simulate \n Common ancestry) --> subpopulations(Simulate \n modern ancestries)
  end

  subgraph Study design
    balance(Simulate numbers \n at each site) -->  ethBalance(Simulate ancestries \n at each site)
  end

  subgraph Subjects
     subjSite(Assign subject \n Site)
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
```



# Genotype simulation

The simulation starts by simulating Single Nucleotide Polymorphisms at $M$ positions sequencing in multiple subjects ($N$) across potentially multiple ancestries ($O$). The genotypes are simulated in multiple steps: 

1. [Simulating allelic frequency of a "common ancester"](#commmon-ancester)
2. [Simulating allelic frequencies of a set of ancestries that are descendent from the "common ancester"](#ancestries)
3. [Simulate subject genotypes based on their assigned ancestry](#)

Each of these steps are outlined in further detail below

## Study design
Simulation of imbalanced study designs are possible both in terms of subjects at each site and in terms of distribution of subject ancestries at each site. If a balanced design is desired, subjects are equally split across each site, and the number of subjects must be divisible by the number of sites. If an imbalanced design is desired, they are sampled from a dirichlet distribution as

$$
  ∀ l \in \{1,\dots, L\}, N_l \stackrel{indep}{\sim} Dirichlet(α) \\
  \text{for the full $O-$vector} \\
  (N_1, \dots, N_L) \sim Dirichlet(α) \\
$$

## Commmon Ancester

Each subject ($i\in \{1\dots N\}$) in this simulation is assumed to come from exactly one of multiple ancestries (there is no admixing). Each ancestry is assumed to spring from a common ancestor (as is supported through modern evolutionary theory). 



```mermaid
%%| label: fig-ancestries
%%| caption: Diagram of deriving ancestries from a common ancestor.
flowchart TB
  common(Common Ancestry)
  a1(Ancestry 1)
  a2(Ancestry 2)
  more("...")
  aO(Ancestry O)

  common --> a1
  common -->a2
  common --> more
  common --> aO
```

The common ancester is defined by a vector of allelic frequencies ($f_{*0}$) across all SNPs ($j\in \{1\dots M\}$). The common allele frequencies are simulated form a uniform distribution with lower and upper parameters 0.05 and 0.95 to avoid allele frequencies that would be filtered out for analysis anyway (minor allele frequencies < 0.05). The sampling distribution is desribed as

$$
  ∀ m∈ \{1, …, M\}, f_{m0} \stackrel{iid}{\sim} Uni(0.1, 0.9) \\
  f_{*0} \sim Unif(0.1, 0.9)\\
$$

## Ancestries
Furthermore, for simulation purposes, we assume that the resulting modern ancestries derived from said common ancestor are derived from stochastic differences in allelic frequencies. More precisely, we assume that each ancestry is a random realization of a Beta distribution with the same mean as the common ancestry and an appropriately chosen variance. This amounts to a sampling as follows

$$
  ∀ k ∈ \{1, …, O\}, ∀ m ∈\{1, …, M\}, f_{mk} \sim Beta(f_{0m}(1- θ_k)/θ_k, (1-f_{0m})(1-θ_k)/θ_k)
$$

This supoposes the allele frequencies of the newer ancestors are random flucuations centered at the allele frequencies of the common ancestor. This is because the mean for the $X \sim Beta(α, β)$ distribution is  

$$
  E(X) = \frac{ α} { α + β} = f_{0m}
$$

And the variance is 

$$
  Var(X) = \frac{ α β}{ (α + β)^2(α + β + 1)} \\
  = f_{0m}(1-f_{0m})θ_k 
$$

Therefore, the simulated allele frequencies will be centered at allele frequencies of the common ancestor, and the spread of the resulting ancestries will be random fluctions around that center controlled by $θ_k$.Theoretically, $θ_k$ could differ for each ancestry, but initially we keep $θ_k$ consistent across all ancestries and the high dimensionality is such that the differences in allele frequency still define distinct clusters.



Insert image of simulation and centers




## Genotypes

The genotypes of each of the subjects are assumed to be independent draws from a $binomial(2, f_{*k})$ given the subjects ancestry k

$$
  ∀ m ∈\{1, …, M\}, n ∈ \{1, …, n\}, G_{mo} \sim Bin(2, f_{mo}), \text{ given subject n in ancestry o} 
$$

# Effects

The effects are simulated such that the phenotypic variance attributable to SNP effects (as opposed to random variances), also defined as the heritabilty ($h^2$), is controlled to equal a user specified input.

$$
  h^2 = \frac{ σ_g^2}{ σ_g^2 + σ_e^2}
$$


## SNP effects

The SNPs effects are supposed to be inversely related to their respective minor allelic frequencies. So, to this end, the SNP effects are sampled as follows
$$
  ∀ m ∈ \{1, …, M\}, o ∈ \{1, …, O\}, β_{mo} ~ N(0, \frac{ σ_g^2}{M f_{mo}(1-f_{mo})})
$$
## Noise
The random noise is simulated so as to satisfy the prescribed heritability so 

$$
  ϵ_n ~ N(0, 1-)
$$

## Site effects

The site effects aren't assumed to be correlated with the SNP effects  and so can either be sample from a normal distribution as $γ_l \sim N(0, σ_s^2)$ or it can be prespecified to an arbitrary set of fixed effects. In some instances, sites can additionally have their own variances (heteroskedastic).



# Phenotypes

The phenotypes are simulated from a linear model combining all of the above effects as 

$$
  Y_{n} = X_cβ_c + ∑_{m=1}^M G_{mn}β_{mo} + ∑_{l=1}^LX_{S,il}β_{S,l} + ϵ_n, \text{Given subject n is in ancestry } o
$$

1. The heritability is controlled to a prespecified value ($h^2$)
2. The affect of a given SNP is related to it's allelic frequency

It has been suggested that a SNP effect is related to its observed frequency. ADD A CITATION AND AN IMAGE FOR THAT.



# Appendix of symbols

| Symbol | Definition |
| ------ | ---------- | 
| $L$ | Number of sites | 
| $M$ | Number of SNPs | 
| $N$ | Number of subjects | 
| $O$ | Number of ancestries | 
| $l$ | site index $l\in \{1, \dots, L\}$ | 
| $m$ | SNP index, $m\in \{1, \dots, M\}$|
| $n$ | Subject index, $n \in \{1, \dots , N\}$ |
| $o$ | Ancestry index index, $o \in \{0, \dots , O\}$ |
| $f$ | allelic frequencies, dimension $M \times O$ |
| $f_{*k}$ | column vector of allelic frequencies for ancestry $k$ |
| $\tau$ | variance associated with simulating allelic frequencies of the ancestries derived from the common ancestor |
| $p_{c}$| Proportion of genome considered causal (with nonzero effect) |
| $p_{s}$| $2$-vector of proportion of genome with similar allele frequencies across ancestries in the casual and in the non-causal regions|
| $N_l$ | is number of subjects at site l |






