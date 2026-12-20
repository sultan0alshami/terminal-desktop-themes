import type { EngineInterface, Register, ThemeSetArgs } from 'claude-code'

import { makeColors } from './make-colors.js'
import { SCENE } from './scene.js'

const SCENE_NAME = 'sadu'

// Day is wool in daylight, tent is the goat-hair tent at night. Saffron is the accent so madder red
// can keep its meaning as danger; sidr green, gold and indigo fill the other roles.
const { theme, problems } = makeColors({
  label: 'Sadu',
  roles: { accent: '#cf7a1b', danger: '#a3231b', success: '#5f7f2a', warning: '#b8901a', pro: '#3f5687' },
  light: {
    gray: {
      anchors: {
        'surface-0': '#ece0cc',
        'surface-1': '#f3eada',
        'surface-2': '#fbf7f0',
        'text-primary': '#2b221c',
        'text-secondary': '#4f4135',
        'text-muted': '#6b5a4a',
      },
    },
  },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#16110d',
        'surface-1': '#1f1813',
        'surface-2': '#261d17',
        'surface-3': '#2c231b',
        'text-primary': '#f1e7d6',
        'text-secondary': '#d3c5ad',
        'text-muted': '#b9a98f',
      },
    },
  },
})

// The scene is the page colour with one woven band across the top, so it needs no glass over it.
const LOOK: ThemeSetArgs = {
  colors: theme,
  backdrop: { scene: SCENE_NAME, glass: false },
}

// Serif headings, as on a woven label. Typed off ThemeSetArgs so it is checked wherever this Claude Code knows style.
type Style = ThemeSetArgs extends { style?: infer Known } ? NonNullable<Known> : object
const STYLE: Style = { Heading: { fontFamily: ['serif'] }, UserMessage: { radius: 10 } }
// Set once a Claude Code from before theme style has refused it.
let isStyleRefused = false

// The theme stands for the session; re-send it when a client attaches so one that joined late gets it.
async function applyLook($: EngineInterface): Promise<void> {
  let set: Awaited<ReturnType<EngineInterface['theme']['set']>> | undefined

  if (!isStyleRefused) {
    try {
      set = await $.theme.set({ ...LOOK, style: STYLE } as ThemeSetArgs)
    } catch {
      isStyleRefused = true
    }
  }
  set ??= await $.theme.set(LOOK)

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

  // Drawn once, as a plain picture. Nothing in it moves.
  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.props.plugin !== $.plugin.name || e.props.scene !== SCENE_NAME) {
      return next(e)
    }
    if (e.surface !== 'desktop' && e.surface !== 'mobile') {
      return next(e)
    }

    const { Svg } = $.ui.resolve(e)

    return <Svg source={SCENE} alt="A band of Sadu weaving across the top of the page: rows of black and white horse teeth and white eye diamonds on madder red, edged in saffron" />
  })
}
