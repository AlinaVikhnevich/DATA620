# Week Four - Assignment Centrality Measures

**DATA 620 | Alina Vikhnevich**

## Proposed Network and Data Source

I propose using Zachary’s Karate Club network to study whether members of two factions differ in network prominence. This small social network is interesting because it connects everyday relationships with the division of a club into two groups.

The network contains 34 members and 78 undirected social ties. Each node represents a member, and each edge represents a relationship between two members. The categorical node attribute, `club`, identifies affiliation with either **Mr. Hi** or **Officer**.

The data are available on the web in the [NetworkX source documentation for the Karate Club graph](https://networkx.org/documentation/stable/_modules/networkx/generators/social.html#karate_club_graph). The published function contains the relationship matrix and the membership list used to assign faction labels. I would scrape these data from the page. This provides a web-based collection method for the same network used in Project 1.

## Research Question and Centrality Measures

Do members of the Mr. Hi and Officer factions differ in degree centrality and eigenvector centrality?

Degree centrality would be the primary focus for this assignment. It measures a member’s number of direct connections divided by the other 33 members. Eigenvector centrality would extend the comparison for Project 1 by considering connections to members who are themselves well connected.

The analysis would treat relationships as present or absent, without weighting the centrality calculations by interaction frequency. The hypotheses would be nondirectional: the null hypothesis is that centrality does not differ between the factions, and the alternative is that it does.

## High-Level Loading and Analysis Plan

1. **Collect the web data.** Use Python’s `requests` and Beautiful Soup to retrieve the NetworkX source documentation and extract the relationship matrix and faction membership list from the `karate_club_graph` section. Record the retrieval date and source version for reproducibility.
2. **Organize the records.** Convert nonzero matrix entries into unique, undirected member pairs. Preserve the source’s member identifiers, numbered 0 through 33, and assign each member the corresponding `club` label.
3. **Build and validate the graph.** Load the member records and relationships into NetworkX. Confirm 34 nodes, 78 edges, no duplicate edges or self-loops, and a valid faction label for every member. Check that each faction contains 17 members.
4. **Calculate centrality.** Calculate unweighted degree centrality and eigenvector centrality for every member using the complete network, then group the resulting scores by faction. Centrality would not be recalculated separately within each faction.
5. **Compare the groups.** Create a pandas table containing member ID, faction, and both centrality scores. Compare group means, medians, and distributions using summary statistics and boxplots. For the subsequent project, Welch’s independent-samples t-test and a two-sided Mann–Whitney U test could supplement these comparisons. Their results would require caution because members’ centrality scores come from the same network and are not independent observations.

Project 1 loads this network directly with `nx.karate_club_graph()`. The proposed scraping route accesses the same published network data; the built-in function could serve as a reference for checking the reconstructed graph. The dataset, categorical groups, and centrality measures would remain consistent across the assignments.

## Hypothetical Outcome

A hypothetical outcome is how many other members a person could reach directly when sharing a club announcement. Members with higher degree centrality would have more direct contacts and therefore potentially more opportunities to spread information. If one faction had higher average degree centrality, its members might, on average, have broader immediate reach.

This would be a hypothesis about communication opportunities, not evidence that messages actually spread farther or that one faction is more influential. Actual communication outcomes would require additional observations, such as who received or shared an announcement. Comparing centrality alone would not establish causation or predict which faction a member would join.

## Scope

This assignment proposes a data source and analysis plan only. It does not report newly collected data, centrality results, or statistical findings. It provides a foundation for Project 1’s comparison of the two factions.

## References

- NetworkX. [Zachary’s Karate Club graph: dataset documentation](https://networkx.org/documentation/stable/reference/generated/networkx.generators.social.karate_club_graph.html).
- NetworkX. [Published source containing the relationship matrix and faction labels](https://networkx.org/documentation/stable/_modules/networkx/generators/social.html#karate_club_graph).
- Zachary, W. W. (1977). An information flow model for conflict and fission in small groups. *Journal of Anthropological Research, 33*, 452–473.
