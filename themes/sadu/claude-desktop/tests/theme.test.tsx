import { expect, test } from 'claude-code/testing'

const BACKDROP = {
  plugin: 'sadu',
  component: 'Backdrop',
  requestId: 'backdrop',
  props: { scene: 'sadu', plugin: 'sadu', glass: false },
} as const

test('session start sets the colours and the woven scene', async ($, on) => {
  const sets: unknown[] = []

  on('theme.set', (_, e) => {
    sets.push(e)

    return { value: { isDrawn: true, requestId: 'theme' } }
  })
  on('session.start', (_, e) => ({ cwd: e.cwd }))

  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })

  const look = sets[0] as { colors?: { label: string }; backdrop?: { scene?: string } }

  expect(look.colors?.label).toBe('Sadu')
  expect(look.backdrop?.scene).toBe('sadu')
})

test('the backdrop draws its scene on desktop and mobile', async $ => {
  for (const surface of ['desktop', 'mobile'] as const) {
    const ui = await $.ui.mount({ ...BACKDROP, surface })

    expect((await ui.find({ type: 'Svg' })) !== undefined).toBe(true)
    await ui.unmount()
  }
})
