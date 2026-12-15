::tldr
- Industrial IoT connects selected machines and sensors to software, so a plant can see what its equipment is doing without waiting for an end-of-shift report.
- The useful applications are practical ones: machine status, condition-based maintenance, production counts, energy and power use, temperature records, quality investigation and asset tracking.
- Nigerian plants have to design for unreliable networks, unstable power, older machines and tight budgets from day one. These are design inputs, not reasons to give up.
- Start with one measured problem and one bounded pilot, record a baseline before installing anything, and expand only when the pilot shows value.
- Keep monitoring separate from machine control. Sending commands back to a machine needs its own safety and security review.
::end

A production manager usually knows when a machine has stopped. The harder questions come earlier. When did the machine start running below its normal level? How long did it stay there? What did that do to the rest of the line? If the answers live in a maintenance notebook and an end-of-shift spreadsheet, most of that history is gone by the time anyone asks.

Industrial IoT (IIoT) closes that gap. It links selected machines and sensors to software that collects readings, stores them and shows them to the people who need them. The readings are only as good as the sensors, the data handling and the people interpreting them, so the technology is the easy part. The design is where projects succeed or fail.

This guide explains what industrial IoT is, where it earns its place in a factory, what makes Nigerian conditions different, and how to move from an idea to a pilot you can measure. It is written for plant managers, operations heads and technology leads who are deciding whether to start.

## what-iiot-means | What industrial IoT means in manufacturing

Industrial IoT is the practice of connecting factory machines, sensors and other equipment to software that collects, processes and displays operational information. The aim is simple: give maintenance, production and management teams a shared and timely view of what the plant is doing.

Four terms get mixed up in project discussions, and mixing them up leads to muddled scope:

- **Internet of Things (IoT):** physical devices that gather information and exchange it with other devices or software over a network.
- **Industrial IoT (IIoT):** IoT applied in factories and other industrial sites, where reliability, safety and security carry more weight than they do in a consumer gadget.
- **Industrial automation:** the technology that controls machines and processes. A programmable logic controller (PLC) is the usual example. It runs a machine's operating sequence.
- **Manufacturing software:** the business and production systems around the plant, such as enterprise resource planning (ERP) and manufacturing execution systems (MES), which handle production orders, inventory, purchasing and quality.

They work together but they do different jobs. A PLC controls the machine. An IIoT platform collects and presents information about it. An ERP system manages the business transactions around it. A project that treats them as interchangeable ends up with an unclear scope and the wrong tool.

## lagos-example | An illustrative example: a packaging line in Ikeja

::box note Illustrative scenario
This example is invented to show how a pilot is shaped. It is not a GreaterHeight client or a completed deployment.
::end

Picture a food-processing plant in Ikeja running a packaging line over two shifts. The maintenance supervisor records breakdowns in a notebook. The production team types hourly output into a spreadsheet. When a conveyor motor starts to overheat, the first sign is usually that the line slows down or stops. Management then has to rebuild the timeline from memory: when did it start, and how much production did we lose?

A focused pilot would fit temperature, vibration and run-status sensors to that motor and a few other points on the line. A gateway on the factory floor would collect the readings locally and keep them even if the internet connection drops. A dashboard would show operating hours, stoppages and abnormal readings, and alerts would go to the maintenance team. For the first few weeks the team would compare the new records against the old breakdown log and the production baseline.

Notice what the pilot leaves out. It does not automate any machine controls and it does not try to connect every asset in the plant. It tests one question: does earlier visibility give the maintenance team enough warning to inspect the motor before an unplanned stop? The plant expands only after measuring alert accuracy, response time, downtime and the cost of the intervention.

::img /assets/images/insights/iot-packaging-line.jpg | Packaging line with a sensor on a conveyor motor and a gateway sending readings to a dashboard | Illustrative image: a monitored packaging line. The scenario is hypothetical.

## how-it-works | How an industrial IoT system works inside a factory

Most deployments follow the same five-stage path for information:

::steps
Machines and sensors produce readings :: Equipment, meters, temperature probes, vibration sensors and other devices report what is happening: running or stopped, how hot, how fast, how much.
Networks and gateways move the data :: Industrial networks and gateways carry readings from the equipment to the next system and translate between protocols when devices speak different ones.
The platform receives and checks the data :: Readings are timestamped, validated, stored and processed, and the platform flags events that need attention.
Dashboards and alerts make it usable :: Operators, maintenance staff and managers each see the trends, reports and alerts that suit their job.
People and connected systems act on it :: Teams inspect equipment, schedule maintenance, adjust production plans and pass relevant records to ERP and other business systems.
::end

This is a general model, not a fixed architecture. The real design depends on the machines, the network, the security requirements and what the plant wants to decide differently.

**Sensors.** Some machines already expose useful data such as running status, fault codes or production counts. Where they do not, you add sensors: temperature and humidity, vibration, pressure and flow, electrical consumption, or simple status and count signals. The goal is not to instrument everything. It is to measure what supports a specific decision. A sensor nobody looks at adds purchase, installation and maintenance cost and delivers nothing.

**Protocols.** Four names come up in almost every project:

::table Common technologies in industrial IoT projects
| Technology | What it is | Where it fits |
| Modbus | A long-established industrial communications protocol, used over serial lines and Ethernet | Many meters, drives and older devices already speak it |
| OPC UA | A platform-independent standard for exchanging industrial data, maintained by the OPC Foundation and published as IEC 62541 | Connecting modern controllers and systems from different vendors |
| MQTT | A lightweight publish-and-subscribe messaging protocol, standardised as ISO/IEC 20922 | Sending device data to a platform, including over weak links |
| Ethernet and wireless | The physical connections between equipment, gateways and the platform | Choice depends on distance, interference, bandwidth and the floor layout |
::end

A plant will not use all four. Start with the interfaces your equipment already supports and add only what the design requires.

## monitoring-vs-control | Keep monitoring separate from machine control

An IIoT monitoring platform should read from the plant, not run it. Existing PLCs and control systems keep doing their established jobs while the monitoring layer collects information from them or from added sensors.

The separation matters for safety and security. Monitoring software must never interfere with control logic or safety functions. If a project later needs remote commands or changes to how a machine runs, treat that as a separate piece of engineering with its own safety review, because a wrong command can damage equipment or hurt people.

## data-quality | Data quality and where the processing happens

Raw readings are not automatically trustworthy. A dropped signal, a communication timeout or a faulty sensor can look like a real measurement if nobody handles it properly. Good designs timestamp every reading, track device health and communication heartbeats, and mark missing or invalid data as a connectivity or quality problem instead of a number.

Some processing belongs close to the machine. This is **edge processing**, and it helps where a response has to be quick or the network is unreliable. Other processing belongs on a central platform, where data from many machines is stored, compared and reported over time. Most real systems use both.

Dashboards deserve the same discipline. A screen crowded with indicators nobody asked for does not improve operations. Start from the users: what does an operator need to know during a shift, what does the maintenance supervisor need to investigate, and what should management see across a production period?

## seven-applications | Seven practical applications in Nigerian manufacturing

Which application comes first depends on the plant's priorities and on what its equipment can report.

**1. Equipment and machine monitoring.** Teams see whether a machine is running, idle or stopped, plus its temperature, vibration, pressure and operating hours. A bearing that creeps above its normal temperature during a shift can be flagged while the machine is still running. An alert is a prompt to investigate, not proof of failure.

**2. Condition-based and predictive maintenance.** The three approaches are different, and the differences matter when you buy:

::table Three maintenance approaches
| Approach | What triggers the work | What it needs |
| Preventive | A fixed calendar or running-hours schedule, whether or not the machine shows wear | A maintenance plan and records |
| Condition-based | Measured conditions crossing a defined limit, such as vibration above a set level | Reliable sensors and sensible thresholds |
| Predictive | A model that estimates the likelihood and timing of failure from history | Enough validated failure history and a sound model |
::end

A threshold alert is not predictive maintenance. A dependable predictive model needs historical data that has been checked against real failures. For most plants, condition-based maintenance is the practical first step, and prediction comes later once enough validated history exists.

**3. Production-line monitoring.** Connected equipment can record counts, running and idle time, interruptions, cycle times and output against target. Supervisors get a timelier view than handwritten logs allow, and the data answers practical questions: which stoppages are most frequent, how long do they last, and where does output fall below plan?

**4. Energy and power monitoring.** Meters and equipment sensors show electricity use by machine or area, generator running hours and fuel use where instrumented, unusual consumption, and energy used per unit of output. For plants that run generators alongside grid power, this shows what each source really costs the business.

**5. Temperature and environmental monitoring.** Food processing, pharmaceutical work and cold storage need close control of temperature and humidity. Sensors record readings, raise alerts when limits are crossed and keep a history that supports internal quality reviews. Set thresholds from the actual operating requirements, not from a vendor's default values.

**6. Quality investigation.** Recording machine temperature, pressure, process time and other variables against each batch gives the team evidence to look at when defects recur. That evidence does not prove cause on its own. Camera-based inspection and computer vision are separate technologies with their own data and validation needs, so do not assume they come with a basic sensor system.

**7. Asset and storage visibility.** Tags and sensors can help locate movable equipment, track storage conditions and support selected material-handling activities. This complements an inventory system. It does not replace one.

::table Illustrative uses by manufacturing environment (examples, not descriptions of specific Nigerian companies)
| Environment | Example IoT application |
| Food and beverage production | Record processing temperatures and monitor storage conditions |
| Plastics manufacturing | Track machine temperature, operating hours and production interruptions |
| Pharmaceutical storage and processing | Monitor temperature and humidity, with alerts when set limits are breached |
::end

## benefits | What manufacturers can gain, and what they cannot be promised

The benefits depend on the use case, the quality of the data and whether the system becomes part of daily work. No technology guarantees a particular financial result, and anyone who promises one before seeing your equipment is guessing.

::table Operational capability and the value it can add
| Capability | Value to the business |
| Equipment monitoring | Visibility into machine condition |
| Condition-based maintenance | Earlier warning of developing problems |
| Production tracking | Timelier, more consistent output figures |
| Energy monitoring | A clearer picture of consumption and cost |
| Environmental monitoring | Better oversight of sensitive production and storage conditions |
| Quality-data collection | Evidence for investigating process variation |
| Asset tracking | Visibility of selected equipment and assets |
::end

Four benefits come up most often in practice.

**Fewer avoidable interruptions.** Early information about equipment condition lets maintenance investigate some problems before they become major stops. It does not eliminate breakdowns. Some failures give little warning, and others never show up in the signals the installed sensors can read.

**Clearer production visibility.** Consistently collected data beats manual updates and periodic reports. Supervisors and managers work from the same figures, which cuts arguments about what happened on a shift.

**Better maintenance priorities.** Condition readings and equipment history let teams inspect the machines that show signs of trouble first, instead of treating every machine identically.

**More informed energy and resource decisions.** Measurement gives evidence for spotting waste and for checking whether a change actually made a difference. Without a baseline and reliable readings, you cannot tell.

## challenges | Challenges of implementing industrial IoT in Nigeria

Treat these as design requirements. It is cheaper to plan for them at the start than to retrofit fixes after installation.

::table Common challenges and the design response
| Challenge | What goes wrong | Design response |
| Unreliable internet | Readings are lost whenever the connection drops | Collect and store locally on a gateway, then synchronise when the link returns (store-and-forward) |
| Unstable power | The gateway shuts down when grid power fails, exactly when you need visibility | Backup power and power management for critical monitoring components |
| Older machines | Equipment has no modern data interface | Retrofit sensors, external meters or gateways, assessed machine by machine |
| Existing systems | Connecting to SCADA, PLC, ERP or MES takes more effort than fitting sensors | Review interfaces and data quality before the scope and budget are fixed |
| Cost | Total cost depends on devices, connectivity, integration, installation and support | Price a defined use case, not a general idea |
| Security | Connected equipment creates new ways in | Segmentation, access control, update management and monitoring |
| People | Alerts nobody owns get ignored | Named alert owners, training and response procedures |
::end

**Connectivity.** Store-and-forward keeps data collection going through an outage, but it does not make every feature work offline. Remote dashboards and cloud reports stay unavailable until the link is back.

**Power.** Sensors, gateways and network equipment all need electricity. How much backup you need depends on how important the data is and how the plant's power is arranged. Decide that early and write it into the design.

**Older machines.** Age alone does not decide whether a machine can be connected. A well-kept older machine with an accessible interface can be easier to integrate than a newer one with a closed system.

**Cost.** There is no single price for a Nigerian factory. Be careful with any estimate given before someone has looked at your equipment and agreed a use case with you.

**Security.** Connecting industrial equipment to a network creates security duties. A sound design addresses device and system authentication, encryption where appropriate, network segmentation, role-based access, controlled software and firmware updates, monitoring for unusual activity, and secure handling of operational data. It usually helps to separate the operational technology (OT) network that supports production from the ordinary business IT network, with tightly controlled links between them. NIST's guide to operational technology security (SP 800-82 Rev. 3) and the ISA/IEC 62443 series are the two references most security teams start from.

**People.** The system should strengthen existing routines, not add a layer of work the team cannot sustain. Someone has to own each alert, investigate it and record what happened. Include training and response procedures in the plan from the start.

## existing-machines | Can industrial IoT connect to the machines you already have?

Often, yes, if the equipment is compatible with the approach. You do not have to replace a production line to start monitoring it. There are three common routes:

::table Ways to connect existing equipment
| Approach | When it fits |
| Use existing machine interfaces | The machine already exposes compatible operational data that can be read safely |
| Fit retrofit sensors | You need measurements the machine does not provide, or its interfaces are limited |
| Add an industrial gateway | Equipment and protocols differ and need a common route to the platform |
::end

::img /assets/images/insights/iot-connection-routes.jpg | Three routes to a monitoring platform: the machine's own interface, a retrofit sensor, and a gateway for mixed protocols | Illustrative image: three ways to connect equipment you already own.

Check compatibility machine by machine before the scope is confirmed. A site survey is cheaper than a change order.

## roadmap | A practical roadmap from problem to pilot

Move from a defined operational problem to a measured pilot, then to a decision about expansion.

::img /assets/images/insights/iot-pilot-decision.jpg | Pilot checks on accuracy, alerts and usefulness leading to three outcomes: extend, redesign or add use cases | Illustrative image: a pilot is judged against the measures agreed before it began.

::steps
Define the operational problem :: Pick an issue that matters and can be measured, such as recurring stoppages, unexplained energy use, poor production visibility or temperature excursions in storage. A clear problem decides what to collect and which machines to include.
Assess machines, interfaces and data :: Review the equipment, existing sensors and interfaces, protocols, power arrangements and software in use. This often changes the scope, because not every machine exposes the same data.
Design the architecture :: Specify devices, gateways, network links, processing, dashboards, alerts and integrations. Say what happens when power or connectivity fails and how the operational network is protected.
Run a focused pilot :: Choose one production area, one group of machines or one bounded use case. Agree the objectives and success measures before installation.
Validate the data and its usefulness :: Test whether readings are accurate and consistent, alerts are meaningful, the system stays reliable and people understand what they see. Above all, check whether the data helps them decide better.
Connect wider systems where there is a reason :: Once the core use case works, link the platform to production, inventory, maintenance, ERP or reporting tools where there is a clear operational need.
Expand on evidence :: Use the pilot results to decide whether to extend, redesign or add use cases. Expand because value was shown, not because more equipment can be connected.
::end

Useful pilot indicators include equipment downtime, mean time between failures where records allow it, mean time to repair, machine utilisation, production output, energy per unit of output, and the share of alerts that received a proper investigation. **Record the baseline before the pilot starts.** Without one you have no honest basis for saying the system made a difference.

## erp-and-mes | How industrial IoT sits alongside ERP and other software

An IIoT platform is one part of a wider manufacturing technology environment, and each system has its own job:

- **IoT platforms** collect and process information from machines and connected devices.
- **Manufacturing execution systems (MES)** support the management and monitoring of production on the factory floor.
- **ERP systems** coordinate procurement, inventory, finance and other business resources.
- **Business intelligence tools** analyse operational and business data for reporting and decisions.

Here is how they connect in practice. A machine reports an abnormal condition. The monitoring platform records it and passes it to the maintenance workflow. Someone raises an inspection request, the team investigates, and the machine's history stays available for later analysis. Each system does its own part and the information moves between them without anyone retyping it.

How hard those links are to build depends on the available APIs, the structure of the data and how well the systems fit together. Assess these dependencies during design, not after purchase. If the business-system side is the larger job, GreaterHeight's [enterprise software services](/what-we-do/enterprise/) cover it, and [legacy modernisation](/what-we-do/enterprise/legacy-modernisation/) matters when the existing systems cannot expose their data.

## choosing-a-partner | Choosing an industrial IoT development partner

A suitable partner understands the factory as well as the software. When you compare providers, ask about six things:

- **Equipment and protocol knowledge.** Can they assess machine interfaces, sensors, gateways and industrial communications, or do they only build dashboards after someone else has collected the data?
- **Software delivery.** Can they build the collection, processing, monitoring, alerting and reporting your use case needs?
- **Integration experience.** Can they work with the equipment you already own and connect to your existing business and factory applications?
- **Reliability and security planning.** Does the proposed design cover network interruptions, power conditions, data integrity, access control and the security of operational technology?
- **A measurable pilot.** Will they define deliverables, objectives, testing, acceptance criteria and the conditions for expansion?
- **Clear scope and support.** Are hardware responsibilities, software deliverables, third-party charges, maintenance and support written down?

::box note Disclosure
GreaterHeight Technologies offers [IoT development services](/what-we-do/enterprise/iot/), so we have an interest in this topic. Use the checklist above on us as you would on any other provider, and ask for the pilot plan and acceptance criteria in writing.
::end

## where-to-start | Where to start

Industrial IoT gives manufacturers better sight of their equipment, conditions and selected activities. Its value does not come from connecting devices for their own sake. It comes from choosing a useful problem, collecting dependable data and making that information part of real maintenance and production routines.

For a Nigerian plant, that means planning around the machines you have, your power and network realities, security, staff readiness and the full cost, not only the price of the sensors. A carefully scoped pilot with a recorded baseline is the cheapest way to find out whether the approach pays off before committing to more. If you are weighing one, our [methodology page](/who-we-are/processes/methodology/) describes how GreaterHeight structures delivery, and you can [contact the team](/contact/) to discuss your operating requirements.

::meta-row

::faq
Q: What is industrial IoT in manufacturing?
A: It is the use of connected machines, sensors and software to collect and present information about factory operations. Manufacturers use it to monitor equipment, follow production and operating conditions, and make better-informed maintenance and production decisions.
Q: Can IoT be installed on existing factory machines?
A: Often, yes, provided the equipment suits the approach. Existing interfaces may expose usable data, retrofit sensors add measurements the machine does not provide, and industrial gateways collect and convert data from different machines. Assess each machine before the scope is confirmed.
Q: Can industrial IoT work without a continuous internet connection?
A: Some of it can, if the design collects and stores readings locally, processes some data at the edge and synchronises later. Not everything stays available: remote dashboards and cloud-hosted reports generally need a connection.
Q: Can an IoT platform integrate with ERP software?
A: In many cases, yes, using APIs, middleware or other supported methods. The effort depends on the ERP's interfaces, the structure of its data and the workflow you want. Assess it during design.
Q: What does industrial IoT cost, and how long does it take?
A: There is no universal figure for either. Cost and timeline depend on the machines and sensors, connectivity, integration, software scope, installation and support. A focused pilot involves less work than a factory-wide rollout, but a reliable estimate needs a defined use case and an assessment of your equipment first.
::end

::sources
- [NIST, SP 800-82 Rev. 3: Guide to Operational Technology (OT) Security (September 2023)](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- [ISA, ISA/IEC 62443 series of standards on industrial automation and control systems security](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards)
- [OPC Foundation, OPC Unified Architecture (OPC UA), standardised as IEC 62541](https://opcfoundation.org/about/opc-technologies/opc-ua/)
- [ISO/IEC 20922:2016, Message Queuing Telemetry Transport (MQTT) v3.1.1](https://www.iso.org/standard/69466.html)
- [OASIS, MQTT Version 3.1.1 specification](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/mqtt-v3.1.1.html)
- [Modbus Organization, Modbus protocol resources](https://modbus.org/)
::end
