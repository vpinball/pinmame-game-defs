import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import { extractCompletionNotes } from './completion-notes.ts'
import { COMPLETION_REQUIREMENTS } from '../app/utils/completion.ts'

test('every canonical missing requirement has an action description', () => {
	const schema = JSON.parse(readFileSync(new URL('../../schemas/machine.schema.json', import.meta.url), 'utf8'))
	assert.deepEqual(Object.keys(COMPLETION_REQUIREMENTS).sort(), [...schema.$defs.coverage.properties.missing.items.enum].sort())
})

// Sample text, not a live record: a record's open items disappear when the game is completed.
test('a report shows its blockers and unresolved evidence, not its retained evidence', () => {
	const report = "# Twilight Zone spatial evidence\n\n## Retained evidence\n\nRetained evidence of the table.\n\n## Blockers\n\n- G.I. strings 01 and 05: a bulb survey of strings 01 and 05 settles their sockets.\n- Street lamp: a photograph or survey of a stock street lamp's sockets.\n\n## Unresolved spatial evidence\n\nThe placements of strings 01 and 05 are observed.\n"
	const notes = extractCompletionNotes(report)
	assert.ok(notes?.includes('a bulb survey of strings 01 and 05'))
	assert.ok(notes?.includes("a photograph or survey of a stock street lamp's sockets"))
	assert.ok(notes?.includes('## Unresolved spatial evidence'))
	assert.ok(!notes?.includes('Retained evidence'))
})

test('blockers fall back to recorded unresolved details, preserving nested headings and CRLF', () => {
	const report = '# Game\r\n\r\n## Blockers\r\nNeed a bulb survey.\r\n### Evidence needed\r\nCount the sockets.\r\n\r\n## Unresolved records\r\n- Lamp 1\r\n\r\n## Counts\r\n100 placements.\r\n'
	assert.equal(extractCompletionNotes(report), '## Blockers\n\nNeed a bulb survey.\n### Evidence needed\nCount the sockets.\n\n## Unresolved records\n\n- Lamp 1')
})

test('a promotion summary does not hide the evidence needed to resolve each blocker', () => {
	const report = '# Time Machine spatial evidence\n\n## Extraction identity\n\nThe table.\n\n## Promotion decision\n\nKeep partial.\n\n## Blockers\n\n- Lamps: A photographed socket/address survey.\n- Switches: Original-machine captures of each bumper/slingshot switch.\n\n## Resolver controls\n\nThe controls.\n'
	const notes = extractCompletionNotes(report)
	assert.ok(notes?.includes('Keep partial.'))
	assert.ok(notes?.includes('A photographed socket/address survey'))
	assert.ok(notes?.includes('Original-machine captures of each bumper/slingshot switch'))
	assert.ok(!notes?.includes('## Resolver controls'))
})

test('knowledge fallback includes the blocker headings that knowledge notes use', () => {
	const headings = [
		'Coverage blockers',
		'Spatial retrofit blocker register',
		'Exact-table spatial evidence and fail-closed blockers',
		'What blocks promotion',
		'What remains unresolved',
		'Unresolved questions',
	]
	for (const heading of headings) {
		const knowledge = `# Game\n\n## Mechanisms\n\nA motor turns.\n\n## ${heading}\n\nThe lamp has no placement.\n\n## Sources\n\nThe manual.\n`
		assert.equal(extractCompletionNotes(knowledge), `## ${heading}\n\nThe lamp has no placement.`, heading)
	}
})

test('blockers say how to settle what is open, without the method', () => {
	const report = '# Avatar spatial evidence\n\n## Method\n\nThe frame is the drawing.\n\n## Blockers\n\n- The left spot lamp: a photograph of a Pro in the single lamp test.\n- The bottom arch: a photograph of its underside.\n\n## Counts\n\n100 placements.\n'
	const notes = extractCompletionNotes(report)
	assert.ok(notes?.includes('The left spot lamp'))
	assert.ok(notes?.includes('a Pro in the single lamp test'))
	assert.ok(notes?.includes('The bottom arch: a photograph of its underside.'))
	assert.ok(!notes?.includes('## Method'))
	assert.ok(!notes?.includes('## Counts'))
})

test('a spatial report shows its blocker and promotion decision, not its evidence', () => {
	const report = '# High Speed spatial evidence\n\n## Evidence decisions\n\n- The upper-right flipper sits on the right.\n- The traffic light is one housing.\n\n## Blockers\n\n- Lamp address 40 (Ramp Earns Hideout Jackpot) is a two-bulb circuit. One bulb is placed; the second has no placement.\n\n## Promotion decision\n\nThe record stays partial.\n\n## Retained evidence\n\n- The table extraction.\n'
	const notes = extractCompletionNotes(report)
	assert.ok(notes?.includes('## Blockers'))
	assert.ok(notes?.includes('Lamp address 40 (Ramp Earns Hideout Jackpot) is a two-bulb circuit'))
	assert.ok(notes?.includes('One bulb is placed; the second has no placement.'))
	assert.ok(notes?.includes('## Promotion decision'))
	const blockers = notes.split('\n\n## Promotion decision')[0]!
	assert.doesNotMatch(blockers, /upper.right flipper|traffic light|stoplight/i)
	assert.ok(!notes?.includes('## Unresolved: which button fires'))
	assert.ok(!notes?.includes('## Spatial gaps that keep this record partial'))
	assert.ok(!notes?.includes('## Retained evidence'))
})

test('a report without blockers says so', () => {
	const report = '# High Speed spatial evidence\n\n## Placements\n\nOne lamp once lacked its second bulb.\n\n## Blockers\n\nNone.\n'
	assert.equal(extractCompletionNotes(report), '## Blockers\n\nNone.')
})

test('spatial gaps and unresolved headings remain supported without matching unrelated gaps', () => {
	const knowledge = '# Game\n\n## Spatial gaps that keep this record partial\nLocate the lamp.\n\n## Unresolved: which button fires\nFind the wiring.\n\n## A gap in the inventory\nAn inventory note.\n'
	assert.equal(extractCompletionNotes(knowledge), '## Spatial gaps that keep this record partial\n\nLocate the lamp.\n\n## Unresolved: which button fires\n\nFind the wiring.')
})

test('absence of completion prose does not invent a blocker', () => {
	assert.equal(extractCompletionNotes('# Game\n\n## Mechanisms\nA motor turns.\n\n## Routes and remaining devices\nMore devices.\n\n## Pinned disagreement, noted but not blocking\nA resolved issue.\n'), null)
})
