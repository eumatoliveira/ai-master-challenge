import "./styles.css";
import { buildDashboardModel } from "./application/lead-scorer";
import { loadDataset } from "./infrastructure/csv";
import { renderDashboard } from "./presentation/render";

const app = document.querySelector<HTMLDivElement>("#app");

if (!app) {
  throw new Error("App root not found.");
}

const appRoot = app;

appRoot.innerHTML = `
  <div class="boot-screen">
    <div class="boot-card">
      <p class="eyebrow">Bootstrapping</p>
      <h1>Loading real pipeline data...</h1>
      <p>Fetching CSVs and porting the Lead Scorer heuristic into the interface.</p>
    </div>
  </div>
`;

const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

function attachParallax(): void {
  if (prefersReducedMotion) {
    return;
  }

  const layers = document.querySelectorAll<HTMLElement>("[data-parallax]");
  const updateParallax = () => {
    const top = window.scrollY;
    layers.forEach((layer) => {
      const speed = Number(layer.dataset.speed ?? "0");
      layer.style.transform = `translate3d(0, ${top * speed}px, 0)`;
    });
  };

  updateParallax();
  window.addEventListener("scroll", updateParallax, { passive: true });
}

async function bootstrap(): Promise<void> {
  try {
    const dataset = await loadDataset();
    const model = buildDashboardModel(dataset);
    appRoot.innerHTML = renderDashboard(model);
    attachParallax();
  } catch (error) {
    appRoot.innerHTML = `
      <div class="boot-screen">
        <div class="boot-card error-card">
          <p class="eyebrow">Load Failure</p>
          <h1>Could not build the dashboard.</h1>
          <p>${error instanceof Error ? error.message : "Unknown error"}</p>
        </div>
      </div>
    `;
  }
}

void bootstrap();
