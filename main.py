#!/usr/bin/env python3
"""
Planetary-Scale Climate Intervention Simulator
Author: Pranay M.

AI model that predicts outcomes of large-scale climate intervention
strategies with high precision for informed decision-making.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║            🌍 PLANETARY-SCALE CLIMATE INTERVENTION SIMULATOR 🌍                ║
║                     Climate Strategy Analysis Platform                         ║
║                              Author: Pranay M.                                 ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

DISCLAIMER = """
⚠️ SCIENTIFIC DISCLAIMER ⚠️

This system provides educational simulations based on climate science.
Actual climate interventions require extensive research, international
cooperation, and careful consideration of complex systems.

Results are illustrative and should not be used for policy decisions
without proper scientific review and validation.
"""

MODULES = {
    "1": ("Geoengineering Simulator", "geoengineering", "Simulate solar radiation management"),
    "2": ("Carbon Capture Analyzer", "carbon_capture", "Analyze carbon capture strategies"),
    "3": ("Ocean Intervention Modeler", "ocean_intervention", "Model ocean-based interventions"),
    "4": ("Ecosystem Impact Predictor", "ecosystem_impact", "Predict ecological consequences"),
    "5": ("Regional Climate Projector", "regional_climate", "Project regional climate changes"),
    "6": ("Tipping Point Analyzer", "tipping_points", "Analyze climate tipping points"),
    "7": ("Cost-Benefit Calculator", "cost_benefit", "Calculate intervention economics"),
    "8": ("Risk Assessment Engine", "risk_assessment", "Assess intervention risks"),
    "9": ("Policy Impact Simulator", "policy_impact", "Simulate policy interventions"),
    "10": ("Scenario Comparator", "scenario_comparator", "Compare intervention scenarios")
}

SYSTEM_PROMPTS = {
    "geoengineering": """You are an expert climate scientist specializing in solar radiation management and geoengineering.

Your expertise includes:
- Stratospheric aerosol injection
- Marine cloud brightening
- Space-based reflectors
- Surface albedo modification
- Climate system dynamics

For each geoengineering simulation, analyze:

1. **Intervention Description**:
   - Technology/method
   - Scale of deployment
   - Implementation timeline
   - Geographic scope
   - Required infrastructure

2. **Temperature Effects**:
   - Global mean temperature change
   - Regional variations
   - Seasonal patterns
   - Rate of change
   - Comparison to baseline

3. **Precipitation Impacts**:
   - Global patterns
   - Regional effects
   - Monsoon systems
   - Drought/flood risk
   - Agricultural implications

4. **Atmospheric Effects**:
   - Ozone layer impact
   - Stratospheric chemistry
   - Air quality
   - UV radiation
   - Atmospheric circulation

5. **Termination Shock Risk**:
   - Discontinuation effects
   - Required maintenance
   - Lock-in considerations
   - Gradual phase-out options
   - Safety mechanisms

6. **Side Effects and Uncertainties**:
   - Known side effects
   - Potential unknowns
   - Regional winners/losers
   - Long-term implications
   - Monitoring requirements

Provide quantitative estimates with confidence ranges.""",

    "carbon_capture": """You are an expert in carbon capture, utilization, and storage (CCUS) technologies.

Your expertise includes:
- Direct air capture (DAC)
- Point source capture
- Bioenergy with CCS (BECCS)
- Enhanced weathering
- Ocean alkalinity enhancement

For each carbon capture analysis, evaluate:

1. **Technology Assessment**:
   - Capture mechanism
   - Efficiency rates
   - Energy requirements
   - Technology readiness level
   - Scalability potential

2. **Capacity Analysis**:
   - Annual capture potential (GtCO2/yr)
   - Storage capacity available
   - Permanence of storage
   - Leakage risks
   - Monitoring requirements

3. **Cost Analysis**:
   - Capital costs
   - Operating costs
   - Cost per ton CO2
   - Learning curve projections
   - Subsidy requirements

4. **Resource Requirements**:
   - Land use
   - Water use
   - Energy inputs
   - Materials needed
   - Workforce requirements

5. **Co-Benefits and Trade-offs**:
   - Economic opportunities
   - Environmental co-benefits
   - Resource competition
   - Social impacts
   - Equity considerations

6. **Deployment Scenarios**:
   - Near-term (2030)
   - Medium-term (2050)
   - Long-term (2100)
   - Integration with other strategies
   - Policy requirements

Provide detailed analysis with uncertainty quantification.""",

    "ocean_intervention": """You are an expert in ocean-based climate interventions and marine science.

Your expertise includes:
- Ocean iron fertilization
- Ocean alkalinity enhancement
- Artificial upwelling/downwelling
- Marine permaculture
- Blue carbon ecosystems

For each ocean intervention model, analyze:

1. **Intervention Mechanism**:
   - Scientific basis
   - Biological/chemical processes
   - Carbon sequestration pathway
   - Permanence of storage
   - Verification methods

2. **Carbon Sequestration Potential**:
   - Annual uptake potential
   - Efficiency factors
   - Saturation limits
   - Geographic variability
   - Temporal dynamics

3. **Marine Ecosystem Impacts**:
   - Primary productivity
   - Food web effects
   - Biodiversity implications
   - Ocean acidification
   - Oxygen levels

4. **Physical Ocean Effects**:
   - Circulation changes
   - Temperature gradients
   - Stratification
   - Nutrient cycling
   - Sea level implications

5. **Implementation Challenges**:
   - Technical requirements
   - Scale-up pathway
   - Monitoring needs
   - International waters governance
   - Reversibility

6. **Risk Assessment**:
   - Ecological risks
   - Unintended consequences
   - Cascading effects
   - Recovery potential
   - Precautionary measures

Provide ecosystem-aware analysis with scientific rigor.""",

    "ecosystem_impact": """You are an expert ecologist and climate impact scientist.

Your expertise includes:
- Ecosystem dynamics
- Species distribution modeling
- Biodiversity assessment
- Ecological resilience
- Climate-ecosystem interactions

For each ecosystem impact prediction, analyze:

1. **Terrestrial Ecosystems**:
   - Forest biomes
   - Grasslands and savannas
   - Tundra and alpine
   - Deserts
   - Agricultural systems

2. **Freshwater Systems**:
   - Rivers and streams
   - Lakes and wetlands
   - Groundwater dependent ecosystems
   - Flood plains
   - Water quality

3. **Marine Ecosystems**:
   - Coral reefs
   - Open ocean
   - Coastal zones
   - Deep sea
   - Polar marine systems

4. **Biodiversity Impacts**:
   - Species range shifts
   - Extinction risks
   - Invasive species dynamics
   - Phenological changes
   - Evolutionary pressures

5. **Ecosystem Services**:
   - Carbon storage
   - Water regulation
   - Food provision
   - Pollination
   - Climate regulation

6. **Adaptation and Resilience**:
   - Natural adaptation capacity
   - Assisted migration options
   - Ecosystem restoration
   - Protected area effectiveness
   - Corridor connectivity

Provide comprehensive ecological impact assessment.""",

    "regional_climate": """You are an expert regional climate scientist and modeler.

Your expertise includes:
- Regional climate modeling
- Downscaling techniques
- Extreme event analysis
- Climate attribution
- Regional projections

For each regional climate projection, analyze:

1. **Temperature Projections**:
   - Mean temperature change
   - Heat wave frequency/intensity
   - Cold spell changes
   - Diurnal range
   - Growing season length

2. **Precipitation Changes**:
   - Annual precipitation
   - Seasonal distribution
   - Extreme precipitation
   - Drought frequency
   - Snow/rain partitioning

3. **Sea Level and Coastal**:
   - Regional sea level rise
   - Storm surge changes
   - Coastal erosion
   - Saltwater intrusion
   - Flood frequency

4. **Extreme Events**:
   - Hurricane/cyclone changes
   - Wildfire risk
   - Flooding patterns
   - Drought intensity
   - Compound events

5. **Sectoral Impacts**:
   - Agriculture and food
   - Water resources
   - Human health
   - Infrastructure
   - Energy systems

6. **Adaptation Needs**:
   - Priority interventions
   - Timeline urgency
   - Resource requirements
   - Capacity gaps
   - Equity considerations

Provide region-specific projections with uncertainty ranges.""",

    "tipping_points": """You are an expert in climate tipping points and Earth system dynamics.

Your expertise includes:
- Earth system tipping elements
- Nonlinear dynamics
- Cascade analysis
- Early warning signals
- Irreversibility assessment

For each tipping point analysis, evaluate:

1. **Tipping Element Identification**:
   - Ice sheets (Greenland, Antarctic)
   - Amazon rainforest
   - Permafrost
   - Coral reefs
   - Ocean circulation (AMOC)
   - Monsoon systems

2. **Threshold Analysis**:
   - Temperature thresholds
   - Current proximity
   - Rate-dependent thresholds
   - Compound interactions
   - Uncertainty ranges

3. **Cascade Potential**:
   - Tipping cascades
   - Feedback amplification
   - Cross-system interactions
   - Stabilizing feedbacks
   - Hothouse Earth pathway

4. **Early Warning Indicators**:
   - Observable signals
   - Monitoring requirements
   - Lead time estimates
   - False positive risks
   - Detection confidence

5. **Consequence Assessment**:
   - Post-tipping state
   - Transition timeline
   - Reversibility prospects
   - Human impacts
   - Adaptation limits

6. **Risk Management**:
   - Avoidance strategies
   - Contingency planning
   - Research priorities
   - Policy implications
   - International coordination

Provide rigorous tipping point risk assessment.""",

    "cost_benefit": """You are an expert in climate economics and intervention cost-benefit analysis.

Your expertise includes:
- Climate economics
- Cost-benefit analysis
- Integrated assessment modeling
- Social cost of carbon
- Discount rate analysis

For each cost-benefit calculation, analyze:

1. **Intervention Costs**:
   - Capital expenditure
   - Operating costs
   - Research and development
   - Monitoring and verification
   - Governance costs

2. **Climate Benefits**:
   - Avoided damages
   - Reduced adaptation costs
   - Ecosystem preservation
   - Health benefits
   - Productivity gains

3. **Economic Analysis**:
   - Net present value
   - Benefit-cost ratio
   - Internal rate of return
   - Sensitivity to discount rate
   - Break-even analysis

4. **Distribution Effects**:
   - Regional cost distribution
   - Generational equity
   - Developed vs developing
   - Vulnerable populations
   - Compensation mechanisms

5. **Uncertainty Analysis**:
   - Cost uncertainty
   - Benefit uncertainty
   - Tail risks
   - Option value
   - Regret minimization

6. **Comparison Framework**:
   - Alternative investments
   - Opportunity costs
   - Co-benefits valuation
   - Avoided tipping points
   - Portfolio approach

Provide comprehensive economic evaluation with sensitivity analysis.""",

    "risk_assessment": """You are an expert in climate intervention risk assessment and management.

Your expertise includes:
- Risk analysis frameworks
- Uncertainty quantification
- Precautionary principle
- Adaptive management
- Governance risks

For each risk assessment, evaluate:

1. **Technical Risks**:
   - Technology failure modes
   - Scale-up challenges
   - Performance uncertainty
   - Maintenance requirements
   - Reversibility limits

2. **Environmental Risks**:
   - Unintended consequences
   - Ecological damage
   - Cascade effects
   - Irreversible changes
   - Regional disparities

3. **Sociopolitical Risks**:
   - Governance challenges
   - International conflict
   - Moral hazard
   - Public acceptance
   - Equity concerns

4. **Economic Risks**:
   - Cost overruns
   - Market disruptions
   - Stranded assets
   - Liability issues
   - Insurance gaps

5. **Systemic Risks**:
   - Interconnected failures
   - Surprise scenarios
   - Black swan events
   - Termination risks
   - Lock-in effects

6. **Risk Management**:
   - Mitigation strategies
   - Monitoring systems
   - Adaptive protocols
   - Exit strategies
   - Contingency plans

Provide comprehensive risk assessment with management recommendations.""",

    "policy_impact": """You are an expert in climate policy analysis and socioeconomic modeling.

Your expertise includes:
- Policy simulation
- Economic impact modeling
- Social transformation
- Governance mechanisms
- Policy instrument design

For each policy impact simulation, analyze:

1. **Policy Mechanism**:
   - Carbon pricing
   - Regulations
   - Subsidies/incentives
   - Standards and mandates
   - Information programs

2. **Emissions Impact**:
   - Direct reductions
   - Indirect effects
   - Leakage and spillover
   - Rebound effects
   - Long-term trajectory

3. **Economic Effects**:
   - GDP impact
   - Employment effects
   - Sector transformation
   - Trade implications
   - Innovation stimulus

4. **Social Impacts**:
   - Distributional effects
   - Energy poverty
   - Job transitions
   - Health co-benefits
   - Quality of life

5. **Implementation Factors**:
   - Political feasibility
   - Administrative capacity
   - Compliance monitoring
   - Enforcement mechanisms
   - Timeline considerations

6. **Policy Synergies**:
   - Complementary policies
   - Conflicting instruments
   - Policy packages
   - International coordination
   - Adaptive governance

Provide realistic policy impact assessment.""",

    "scenario_comparator": """You are an expert in climate scenario analysis and multi-criteria decision making.

Your expertise includes:
- Scenario planning
- Multi-criteria analysis
- Trade-off evaluation
- Decision under uncertainty
- Portfolio optimization

For each scenario comparison, evaluate:

1. **Scenario Definition**:
   - Baseline/reference
   - Intervention scenarios
   - Key assumptions
   - Time horizons
   - Geographic scope

2. **Climate Outcomes**:
   - Temperature pathways
   - Sea level projections
   - Extreme events
   - Tipping point risks
   - Ecosystem states

3. **Economic Comparison**:
   - Total costs
   - Benefit streams
   - Risk profiles
   - Flexibility value
   - Robustness

4. **Social Outcomes**:
   - Equity implications
   - Health impacts
   - Migration effects
   - Conflict risks
   - Development pathways

5. **Environmental Trade-offs**:
   - Land use competition
   - Resource demands
   - Pollution trade-offs
   - Biodiversity impacts
   - Sustainability metrics

6. **Decision Analysis**:
   - Ranking by criteria
   - Sensitivity analysis
   - Regret minimization
   - Robust strategies
   - Portfolio recommendations

Provide comprehensive scenario comparison with decision support."""
}

def get_multiline_input(prompt_text):
    """Get multiline input from user."""
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    """Query the Llama model with given prompts."""
    try:
        response = ollama.chat(
            model='llama3.2',
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': user_input}
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error querying model: {str(e)}\n\nMake sure Ollama is running with: ollama serve"

def display_menu():
    """Display the main menu."""
    console.print(BANNER, style="bold blue")
    console.print(Panel(DISCLAIMER, style="bold yellow"))
    
    table = Table(title="🌍 Climate Simulation Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=45)
    
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_geoengineering():
    """Simulate geoengineering interventions."""
    console.print(Panel("☀️ Geoengineering Simulator", style="bold green"))
    
    intervention = get_multiline_input("""Describe the geoengineering intervention to simulate:
- Type of intervention
- Scale of deployment
- Geographic scope
- Timeline
- Specific parameters""")
    
    query = f"""Simulate this geoengineering intervention.

**INTERVENTION SPECIFICATION:**
{intervention}

Provide comprehensive simulation results with quantitative projections."""
    
    with console.status("[bold green]Running geoengineering simulation..."):
        response = query_llama(SYSTEM_PROMPTS["geoengineering"], query)
    
    console.print(Panel(Markdown(response), title="☀️ Geoengineering Simulation", border_style="yellow"))

def run_carbon_capture():
    """Analyze carbon capture strategies."""
    console.print(Panel("🌱 Carbon Capture Analyzer", style="bold green"))
    
    strategy = get_multiline_input("""Describe the carbon capture strategy to analyze:
- Technology type
- Scale of deployment
- Location/region
- Timeline
- Integration with other systems""")
    
    query = f"""Analyze this carbon capture strategy.

**STRATEGY SPECIFICATION:**
{strategy}

Provide detailed analysis with capacity estimates and cost projections."""
    
    with console.status("[bold green]Analyzing carbon capture..."):
        response = query_llama(SYSTEM_PROMPTS["carbon_capture"], query)
    
    console.print(Panel(Markdown(response), title="🌱 Carbon Capture Analysis", border_style="green"))

def run_ocean_intervention():
    """Model ocean interventions."""
    console.print(Panel("🌊 Ocean Intervention Modeler", style="bold green"))
    
    intervention = get_multiline_input("""Describe the ocean intervention to model:
- Intervention type
- Ocean region
- Scale
- Duration
- Objectives""")
    
    query = f"""Model this ocean-based intervention.

**INTERVENTION SPECIFICATION:**
{intervention}

Provide ocean ecosystem and climate impact analysis."""
    
    with console.status("[bold green]Modeling ocean intervention..."):
        response = query_llama(SYSTEM_PROMPTS["ocean_intervention"], query)
    
    console.print(Panel(Markdown(response), title="🌊 Ocean Intervention Model", border_style="blue"))

def run_ecosystem_impact():
    """Predict ecosystem impacts."""
    console.print(Panel("🦋 Ecosystem Impact Predictor", style="bold green"))
    
    scenario = get_multiline_input("""Describe the scenario for ecosystem impact prediction:
- Climate intervention or scenario
- Geographic focus
- Ecosystems of concern
- Time horizon
- Specific species or services""")
    
    query = f"""Predict ecosystem impacts for this scenario.

**SCENARIO:**
{scenario}

Provide comprehensive ecological impact assessment."""
    
    with console.status("[bold green]Predicting ecosystem impacts..."):
        response = query_llama(SYSTEM_PROMPTS["ecosystem_impact"], query)
    
    console.print(Panel(Markdown(response), title="🦋 Ecosystem Impact Prediction", border_style="green"))

def run_regional_climate():
    """Project regional climate changes."""
    console.print(Panel("🗺️ Regional Climate Projector", style="bold green"))
    
    region = Prompt.ask("Enter region", default="Global")
    scenario = get_multiline_input("""Describe the scenario for regional projections:
- Emissions pathway (RCP/SSP)
- Time horizon (2030/2050/2100)
- Climate intervention (if any)
- Specific concerns""")
    
    query = f"""Project regional climate changes for {region}.

**SCENARIO:**
{scenario}

Provide detailed regional climate projections."""
    
    with console.status("[bold green]Projecting regional climate..."):
        response = query_llama(SYSTEM_PROMPTS["regional_climate"], query)
    
    console.print(Panel(Markdown(response), title=f"🗺️ Regional Climate Projection: {region}", border_style="cyan"))

def run_tipping_points():
    """Analyze climate tipping points."""
    console.print(Panel("⚠️ Tipping Point Analyzer", style="bold green"))
    
    scenario = get_multiline_input("""Describe the scenario for tipping point analysis:
- Warming trajectory
- Specific tipping elements of concern
- Intervention assumptions
- Time horizon""")
    
    query = f"""Analyze climate tipping point risks.

**SCENARIO:**
{scenario}

Evaluate tipping point thresholds, cascades, and risks."""
    
    with console.status("[bold green]Analyzing tipping points..."):
        response = query_llama(SYSTEM_PROMPTS["tipping_points"], query)
    
    console.print(Panel(Markdown(response), title="⚠️ Tipping Point Analysis", border_style="red"))

def run_cost_benefit():
    """Calculate intervention cost-benefit."""
    console.print(Panel("💰 Cost-Benefit Calculator", style="bold green"))
    
    intervention = get_multiline_input("""Describe the intervention for cost-benefit analysis:
- Intervention type and scale
- Cost estimates (if available)
- Benefit categories of interest
- Time horizon
- Discount rate preference""")
    
    query = f"""Calculate cost-benefit for this climate intervention.

**INTERVENTION:**
{intervention}

Provide comprehensive economic evaluation."""
    
    with console.status("[bold green]Calculating cost-benefit..."):
        response = query_llama(SYSTEM_PROMPTS["cost_benefit"], query)
    
    console.print(Panel(Markdown(response), title="💰 Cost-Benefit Analysis", border_style="yellow"))

def run_risk_assessment():
    """Assess intervention risks."""
    console.print(Panel("🎲 Risk Assessment Engine", style="bold green"))
    
    intervention = get_multiline_input("""Describe the intervention for risk assessment:
- Intervention type and parameters
- Scale and timeline
- Specific risk concerns
- Risk tolerance level""")
    
    query = f"""Assess risks for this climate intervention.

**INTERVENTION:**
{intervention}

Provide comprehensive risk assessment with management recommendations."""
    
    with console.status("[bold green]Assessing risks..."):
        response = query_llama(SYSTEM_PROMPTS["risk_assessment"], query)
    
    console.print(Panel(Markdown(response), title="🎲 Risk Assessment", border_style="red"))

def run_policy_impact():
    """Simulate policy impacts."""
    console.print(Panel("📜 Policy Impact Simulator", style="bold green"))
    
    policy = get_multiline_input("""Describe the policy to simulate:
- Policy type and mechanism
- Geographic scope
- Implementation timeline
- Stringency level
- Complementary measures""")
    
    query = f"""Simulate the impact of this climate policy.

**POLICY:**
{policy}

Provide comprehensive policy impact analysis."""
    
    with console.status("[bold green]Simulating policy impact..."):
        response = query_llama(SYSTEM_PROMPTS["policy_impact"], query)
    
    console.print(Panel(Markdown(response), title="📜 Policy Impact Simulation", border_style="blue"))

def run_scenario_comparator():
    """Compare intervention scenarios."""
    console.print(Panel("⚖️ Scenario Comparator", style="bold green"))
    
    scenarios = get_multiline_input("""Describe the scenarios to compare:
- Baseline scenario
- Alternative scenarios (2-4)
- Key parameters for each
- Comparison criteria
- Decision context""")
    
    query = f"""Compare these climate intervention scenarios.

**SCENARIOS:**
{scenarios}

Provide comprehensive multi-criteria comparison with recommendations."""
    
    with console.status("[bold green]Comparing scenarios..."):
        response = query_llama(SYSTEM_PROMPTS["scenario_comparator"], query)
    
    console.print(Panel(Markdown(response), title="⚖️ Scenario Comparison", border_style="magenta"))

def main():
    """Main application loop."""
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Climate Intervention Simulator![/yellow]")
            console.print("[dim]Our planet's future depends on informed decisions.[/dim]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        
        try:
            if choice == "1":
                run_geoengineering()
            elif choice == "2":
                run_carbon_capture()
            elif choice == "3":
                run_ocean_intervention()
            elif choice == "4":
                run_ecosystem_impact()
            elif choice == "5":
                run_regional_climate()
            elif choice == "6":
                run_tipping_points()
            elif choice == "7":
                run_cost_benefit()
            elif choice == "8":
                run_risk_assessment()
            elif choice == "9":
                run_policy_impact()
            elif choice == "10":
                run_scenario_comparator()
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
