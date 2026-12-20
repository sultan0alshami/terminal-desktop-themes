import type { EngineInterface, Register, ThemeSetArgs } from 'claude-code'

import { makeColors } from './make-colors.js'

// Najd at night: a deep blue page, near-white text, cyan as the accent, with a mint green,
// an amber and a soft red for the states and violet for the rest.
const { theme, problems } = makeColors({
  label: 'Saut Najdi',
  only: 'dark',
  roles: { accent: '#5fd8f2', danger: '#ff6b7f', success: '#5ee0b0', warning: '#f5c26b', pro: '#b98ce0' },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#080d1c',
        'surface-1': '#0c1326',
        'surface-2': '#0f1730',
        'surface-3': '#131c38',
        'text-primary': '#eef1f8',
        'text-secondary': '#c9d0e0',
        'text-muted': '#aeb8cd',
      },
    },
  },
})

// A still ground the app draws by itself: no render hook, nothing moving.
const LOOK: ThemeSetArgs = {
  colors: theme,
  backdrop: { color: '#080d1c' },
}

// The theme stands for the session; re-send it when a client attaches so one that joined late gets it.
async function applyLook($: EngineInterface): Promise<void> {
  const set = await $.theme.set(LOOK)

  $.ui.status(set.isDrawn ? undefined : set.reason)
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const unpainted = problems.find(line => line.startsWith("Desktop won't paint"))

    if (unpainted !== undefined) {
      $.ui.toast(unpainted)
    }
    await applyLook($)

    return next(e)
  })

  on('session.attach', async ($, e, next) => {
    const result = await next(e)

    await applyLook($)

    return result
  })
}
