import type { DashboardModel, ScoredDeal } from "../domain/types";
import { formatDate, formatMoney, formatPercent } from "./format";

function scoreTone(score: number): string {
  if (score >= 75) return "high";
  if (score >= 60) return "medium";
  return "low";
}

function renderTopDeals(topDeals: ScoredDeal[]): string {
  return topDeals
    .map(
      (deal) => `
        <article class="top-deal-card">
          <header>
            <h4>${deal.account}</h4>
            <span class="score-pill ${scoreTone(deal.priorityScore)}">${Math.round(deal.priorityScore)}</span>
          </header>
          <p>${deal.whyNow}</p>
          <small>${deal.nextAction}</small>
        </article>
      `
    )
    .join("");
}

export function renderDashboard(model: DashboardModel): string {
  const topDeal = model.scoredDeals[0];
  const hotDeals = model.scoredDeals.filter((deal) => deal.priorityScore >= 75).length;
  const atRiskDeals = model.scoredDeals.filter((deal) => deal.freshnessScore <= 0.4).length;
  const totalImpact = model.scoredDeals.reduce((sum, deal) => sum + deal.estimatedRevenueImpact, 0);

  return `
    <div class="shell">
      <aside class="rail glass">
        <div class="brand">
          <div class="brand-mark">PI</div>
          <div>
            <p class="eyebrow">Live Logic</p>
            <h1>Pipeline Intelligence</h1>
          </div>
        </div>
        <nav class="nav">
          <a href="#overview">Overview</a>
          <a href="#queue">Priority Queue</a>
          <a href="#explainer">Deal Explainer</a>
          <a href="#manager">Manager View</a>
          <a href="#methodology">Methodology</a>
        </nav>
        <div class="rail-card">
          <p class="eyebrow">Reference Date</p>
          <strong>${formatDate(model.context.referenceDate)}</strong>
          <span>${model.context.historicalDeals} historical deals in baseline.</span>
        </div>
      </aside>

      <main class="content">
        <section class="hero section glass" id="overview">
          <div class="parallax-layer nebula" data-parallax data-speed="0.12"></div>
          <div class="parallax-layer grid-glow" data-parallax data-speed="0.06"></div>
          <div class="hero-copy">
            <p class="eyebrow">Monday Morning View</p>
            <h2>Now driven by the real Lead Scorer heuristic, not placeholder cards.</h2>
            <p class="lede">
              The interface now consumes the same ranking dimensions as the Python baseline: historical win signal,
              stage momentum, account fit, freshness and rep focus capacity.
            </p>
          </div>
          <div class="hero-panel glass">
            <p class="eyebrow">System Warning</p>
            <h3>${model.context.warnings[0] ?? "No blocking data warnings."}</h3>
            <p>Global win rate baseline: ${formatPercent(model.context.globalWinRate)}.</p>
          </div>
        </section>

        <section class="metrics section">
          <article class="metric-card glass">
            <p>Open Deals</p>
            <strong>${model.scoredDeals.length}</strong>
            <span class="tone neutral">Prospecting + Engaging only</span>
          </article>
          <article class="metric-card glass">
            <p>Hot Deals</p>
            <strong>${hotDeals}</strong>
            <span class="tone up">Score >= 75</span>
          </article>
          <article class="metric-card glass">
            <p>Deals At Risk</p>
            <strong>${atRiskDeals}</strong>
            <span class="tone down">Freshness <= 0.40</span>
          </article>
          <article class="metric-card glass">
            <p>Estimated Impact</p>
            <strong>${formatMoney(totalImpact)}</strong>
            <span class="tone up">Weighted by account fit</span>
          </article>
        </section>

        <section class="split section" id="queue">
          <div class="panel wide glass">
            <div class="panel-head">
              <div>
                <p class="eyebrow">Priority Queue</p>
                <h3>Top opportunities ranked from real CSV data</h3>
              </div>
              <div class="chip-row">
                <span class="chip">Median won cycle: ${model.context.medianWonCycleDays}d</span>
                <span class="chip">Global WR: ${formatPercent(model.context.globalWinRate)}</span>
              </div>
            </div>
            <div class="table-wrap">
              <table>
                <thead>
                  <tr>
                    <th>Rank</th>
                    <th>Score</th>
                    <th>Account</th>
                    <th>Rep</th>
                    <th>Stage</th>
                    <th>Product</th>
                    <th>Impact</th>
                    <th>Why now</th>
                  </tr>
                </thead>
                <tbody>
                  ${model.topDeals
                    .map(
                      (deal) => `
                        <tr>
                          <td>#${deal.queueRank}</td>
                          <td><span class="score-pill ${scoreTone(deal.priorityScore)}">${Math.round(deal.priorityScore)}</span></td>
                          <td>${deal.account}</td>
                          <td>${deal.salesAgent}</td>
                          <td>${deal.dealStage}</td>
                          <td>${deal.product}</td>
                          <td>${formatMoney(deal.estimatedRevenueImpact)}</td>
                          <td>${deal.whyNow}</td>
                        </tr>
                      `
                    )
                    .join("")}
                </tbody>
              </table>
            </div>
          </div>
          <div class="panel glass stack">
            <div>
              <p class="eyebrow">Top 5 Focus</p>
              <h3>These deals carry the highest weighted impact right now</h3>
            </div>
            ${renderTopDeals(model.topDeals)}
          </div>
        </section>

        <section class="split section" id="explainer">
          <div class="panel glass explainer">
            <div class="panel-head">
              <div>
                <p class="eyebrow">Deal Explainer</p>
                <h3>${topDeal.account} | ${Math.round(topDeal.priorityScore)}/100</h3>
              </div>
              <div class="gauge">
                <div class="gauge-arc"></div>
                <span>${Math.round(topDeal.priorityScore)}</span>
              </div>
            </div>
            <div class="breakdown">
              ${Object.entries(topDeal.scoreBreakdown)
                .map(
                  ([label, score]) => `
                    <div class="bar-row">
                      <span>${label}</span>
                      <div><i style="width: ${score}%"></i></div>
                      <strong>${score}/100</strong>
                    </div>
                  `
                )
                .join("")}
            </div>
          </div>
          <div class="panel glass coach-card">
            <p class="eyebrow">Recommended Action</p>
            <h3>${topDeal.nextAction}</h3>
            <p>${topDeal.whyNow}</p>
            <small>Priority band: ${topDeal.priorityBand}. Rep baseline win rate: ${formatPercent(topDeal.salesAgentWinRate)}.</small>
          </div>
        </section>

        <section class="section" id="manager">
          <div class="panel glass">
            <div class="panel-head">
              <div>
                <p class="eyebrow">Manager View</p>
                <h3>Rep summary from the same scored queue</h3>
              </div>
              <span class="chip">${model.managerRows.length} reps with open deals</span>
            </div>
            <div class="manager-grid">
              ${model.managerRows
                .slice(0, 6)
                .map(
                  (row) => `
                    <article class="manager-card">
                      <header>
                        <h4>${row.salesAgent}</h4>
                        <span>${row.manager}</span>
                      </header>
                      <dl>
                        <div><dt>Hot</dt><dd>${row.hotDeals}</dd></div>
                        <div><dt>Risk</dt><dd>${row.riskDeals}</dd></div>
                        <div><dt>Avg</dt><dd>${row.avgScore}</dd></div>
                        <div><dt>WR</dt><dd>${formatPercent(row.winRate)}</dd></div>
                      </dl>
                      <small>${row.regionalOffice} | ${formatMoney(row.pipelineValue)}</small>
                    </article>
                  `
                )
                .join("")}
            </div>
          </div>
        </section>

        <section class="section" id="methodology">
          <div class="panel glass">
            <div class="panel-head">
              <div>
                <p class="eyebrow">Methodology</p>
                <h3>Same scoring dimensions used in the Python baseline</h3>
              </div>
              <span class="chip">Heuristic model ported to TypeScript</span>
            </div>
            <div class="method-grid">
              <article class="method-card">
                <div class="method-top"><h4>Historical Win Signal</h4><span>30%</span></div>
                <p>Smoothed priors by rep, manager, region, product, series and sector.</p>
              </article>
              <article class="method-card">
                <div class="method-top"><h4>Stage Momentum</h4><span>23%</span></div>
                <p>Prospecting starts lower than Engaging to reflect nearer-term conversion energy.</p>
              </article>
              <article class="method-card">
                <div class="method-top"><h4>Account Fit</h4><span>20%</span></div>
                <p>Company age, revenue and employee size are ranked and blended.</p>
              </article>
              <article class="method-card">
                <div class="method-top"><h4>Freshness</h4><span>15%</span></div>
                <p>Deals decay as they age beyond the median won cycle or miss engage dates.</p>
              </article>
              <article class="method-card">
                <div class="method-top"><h4>Rep Focus Capacity</h4><span>12%</span></div>
                <p>Reps carrying fewer open deals receive more focus capacity.</p>
              </article>
            </div>
          </div>
        </section>
      </main>
    </div>
  `;
}
